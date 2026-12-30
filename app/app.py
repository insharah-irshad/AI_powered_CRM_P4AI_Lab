"""CRM screens. This file only talks to services.py."""
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import style
import services

st.set_page_config(page_title="AI CRM", layout="wide")

LEVEL_COLORS = {"high": "red", "medium": "orange", "low": "green"}
PRIORITY_ORDER = {"high": 0, "medium": 1, "low": 2}
CATEGORIES = ["billing", "technical", "service", "general"]

# numbers from notebooks/train_model.ipynb (test set, threshold 0.5)
MODEL_RESULTS = pd.DataFrame(
    {"Model": ["Logistic Regression", "Random Forest", "XGBoost (used)"],
     "Precision": [0.658, 0.656, 0.661],
     "Recall": [0.567, 0.505, 0.532],
     "F1": [0.609, 0.571, 0.590],
     "ROC-AUC": [0.842, 0.842, 0.840]})


# ---------- helpers ----------
def level(score):
    return "high" if score >= 0.6 else "medium" if score >= 0.3 else "low"


def risk_table(df):
    """Table of customers with a coloured risk level."""
    view = df[["customerID", "Contract", "tenure", "MonthlyCharges", "risk"]].copy()
    view["level"] = view["risk"].apply(level)
    styled = (view.style
              .map(lambda v: f"color: {LEVEL_COLORS[v]}; font-weight: bold",
                   subset=["level"])
              .format({"risk": "{:.0%}", "MonthlyCharges": "{:.2f}"}))
    st.dataframe(styled, hide_index=True, width="stretch")


def flash(message):
    """Keep a success message visible after the page reloads."""
    st.session_state["flash"] = message
    st.rerun()


@st.cache_data
def overall_factors():          # slow to calculate, so do it once
    return services.get_overall_factors()


def factor_chart():
    factors = overall_factors()
    fig = px.bar(x=list(factors.values()), y=list(factors), orientation="h",
                 labels={"x": "Average influence on risk", "y": "Factor"},
                 title="What affects churn the most")
    fig.update_yaxes(autorange="reversed")
    st.plotly_chart(fig, width="stretch")


# ---------- customer form (used for add and edit) ----------
def customer_fields(prefix, current):
    def pick(label, field, options):
        value = current.get(field)
        index = options.index(value) if value in options else 0
        return st.selectbox(label, options, index=index, key=f"{prefix}_{field}")

    def number(label, field, step):
        value = current.get(field)
        value = type(step)(value) if value is not None and pd.notna(value) else type(step)(0)
        return st.number_input(label, min_value=type(step)(0), value=value,
                               step=step, key=f"{prefix}_{field}")

    yes_no = ["No", "Yes"]
    a, b, c = st.columns(3)
    with a:
        data = {"gender": pick("Gender", "gender", ["Female", "Male"]),
                "SeniorCitizen": 1 if st.selectbox(
                    "Senior citizen", yes_no,
                    index=int(current.get("SeniorCitizen", 0) or 0),
                    key=f"{prefix}_senior") == "Yes" else 0,
                "Partner": pick("Partner", "Partner", yes_no),
                "Dependents": pick("Dependents", "Dependents", yes_no),
                "tenure": number("Months with us", "tenure", 1),
                "Contract": pick("Contract", "Contract",
                                 ["Month-to-month", "One year", "Two year"]),
                "PaperlessBilling": pick("Paperless billing", "PaperlessBilling", yes_no)}
    with b:
        data.update({
            "PhoneService": pick("Phone service", "PhoneService", ["Yes", "No"]),
            "MultipleLines": pick("Multiple lines", "MultipleLines", yes_no),
            "InternetService": pick("Internet service", "InternetService",
                                    ["DSL", "Fiber optic", "No"]),
            "OnlineSecurity": pick("Online security", "OnlineSecurity", yes_no),
            "OnlineBackup": pick("Online backup", "OnlineBackup", yes_no),
            "DeviceProtection": pick("Device protection", "DeviceProtection", yes_no),
            "TechSupport": pick("Tech support", "TechSupport", yes_no)})
    with c:
        data.update({
            "StreamingTV": pick("Streaming TV", "StreamingTV", yes_no),
            "StreamingMovies": pick("Streaming movies", "StreamingMovies", yes_no),
            "PaymentMethod": pick("Payment method", "PaymentMethod",
                                  ["Electronic check", "Mailed check",
                                   "Bank transfer (automatic)",
                                   "Credit card (automatic)"]),
            "MonthlyCharges": number("Monthly charges", "MonthlyCharges", 1.0),
            "TotalCharges": number("Total charges", "TotalCharges", 1.0)})

    # keep the values consistent with the Telco data
    if data["PhoneService"] == "No":
        data["MultipleLines"] = "No phone service"
    if data["InternetService"] == "No":
        for field in ("OnlineSecurity", "OnlineBackup", "DeviceProtection",
                      "TechSupport", "StreamingTV", "StreamingMovies"):
            data[field] = "No internet service"
    return data


# ---------- pages ----------
def dashboard():
    st.title("Dashboard")
    customers = services.get_customers()
    tickets = services.get_tickets()
    revenue = (customers["risk"] * customers["MonthlyCharges"]).sum()

    a, b, c, d = st.columns(4)
    a.metric("Customers", f"{len(customers):,}")
    b.metric("High risk", f"{int((customers['risk'] >= 0.6).sum()):,}")
    c.metric("Open tickets", int((tickets["status"] == "open").sum()))
    d.metric("Revenue at risk / month", f"${revenue:,.0f}")

    left, right = st.columns(2)
    counts = (customers["risk"].apply(level).value_counts()
              .reindex(["high", "medium", "low"], fill_value=0))
    donut = px.pie(names=counts.index, values=counts.values, hole=0.6,
                   color=counts.index, color_discrete_map=LEVEL_COLORS,
                   title="Customers by risk level")
    left.plotly_chart(donut, width="stretch")
    with right:
        factor_chart()

    if not tickets.empty:
        by_month = (tickets.assign(month=tickets["created_at"].str[:7])
                    .groupby(["month", "sentiment"]).size().reset_index(name="tickets"))
        fig = px.bar(by_month, x="month", y="tickets", color="sentiment",
                     barmode="group", title="Sentiment by month",
                     color_discrete_map={"negative": "red", "neutral": "gray",
                                         "positive": "green"})
        fig.update_xaxes(type="category")
        st.plotly_chart(fig, width="stretch")

    st.subheader("Customers to contact first")
    risk_table(customers.nlargest(10, "risk"))


def customers_page():
    st.title("Customer Profile")
    customers = services.get_customers()

    with st.expander("Add customer"):
        with st.form("add_form"):
            new_id = st.text_input("New customer ID")
            data = customer_fields("add", {})
            if st.form_submit_button("Add customer"):
                new_id = new_id.strip()
                if not new_id:
                    st.warning("Please type a customer ID.")
                else:
                    try:
                        services.add_customer({"customerID": new_id, **data})
                    except ValueError as error:
                        st.error(str(error))
                    else:
                        st.session_state["search"] = new_id
                        flash(f"Customer {new_id} added.")

    a, b = st.columns(2)
    search = a.text_input("Search by ID", key="search").strip()
    ids = customers["customerID"]
    if search:
        ids = ids[ids.str.contains(search, case=False, regex=False)]
    if ids.empty:
        st.warning("No customer found.")
        return
    cid = b.selectbox("Customer", sorted(ids, key=lambda i: i.lower() != search.lower()))
    customer = customers[customers["customerID"] == cid].iloc[0].to_dict()
    score, reasons = services.predict_churn(cid)
    name = level(score)

    with st.container(border=True):
        st.subheader(cid)
        st.markdown(f":{LEVEL_COLORS[name]}-background[**{name.upper()} RISK**]")
        x, y, z = st.columns(3)
        x.metric("Months with us", int(customer["tenure"]))
        y.metric("Monthly charges", f"${customer['MonthlyCharges']:,.2f}")
        z.metric("Contract", customer["Contract"])

    left, right = st.columns(2)
    gauge = go.Figure(go.Indicator(
        mode="gauge+number", value=round(score * 100),
        number={"suffix": "%"}, title={"text": "Likely to leave (estimate)"},
        gauge={"axis": {"range": [0, 100]}, "bar": {"color": "#8b5cf6"},
               "steps": [{"range": [0, 30], "color": "#14532d"},
                         {"range": [30, 60], "color": "#7c4a03"},
                         {"range": [60, 100], "color": "#7f1d1d"}]}))
    gauge.update_layout(height=300, paper_bgcolor="rgba(0,0,0,0)",
                        font={"color": "white"})
    left.plotly_chart(gauge, width="stretch")
    with right:
        with st.container(border=True):
            st.markdown("**Why**")
            for reason in reasons:
                st.write("-", reason)
        with st.container(border=True):
            st.markdown("**What to do**")
            for action in services.get_actions(cid):
                st.write("-", action)

    t_details, t_history, t_complaints, t_edit = st.tabs(
        ["Details", "History", "Complaints", "Edit"])

    with t_details:
        details = {k: str(v) for k, v in customer.items()
                   if k != "risk" and pd.notna(v)}
        st.dataframe(pd.DataFrame(details.items(), columns=["Field", "Value"]),
                     hide_index=True, width="stretch")

    with t_history:
        history = services.get_history(cid)
        if history.empty:
            st.info("No purchases or calls yet.")
        else:
            st.dataframe(history.sort_values("created_at", ascending=False)
                         [["created_at", "type", "note"]],
                         hide_index=True, width="stretch")
        with st.form("interaction_form", clear_on_submit=True):
            kind = st.selectbox("Type", ["purchase", "call"])
            note = st.text_input("Note")
            if st.form_submit_button("Add to history"):
                if note.strip():
                    services.add_interaction(cid, kind, note.strip())
                    flash("History updated.")
                else:
                    st.warning("Please type a note.")

    with t_complaints:
        tickets = services.get_tickets()
        mine = tickets[tickets["customerID"] == cid]
        if mine.empty:
            st.info("No complaints.")
        else:
            st.dataframe(mine[["created_at", "text", "category", "sentiment",
                               "priority", "status"]],
                         hide_index=True, width="stretch")

    with t_edit:
        with st.form(f"edit_form_{cid}"):
            data = customer_fields(f"edit_{cid}", customer)
            if st.form_submit_button("Save changes"):
                services.update_customer(cid, data)
                flash("Customer updated.")


def tickets_page():
    st.title("Support Tickets")
    ids = services.get_customers()["customerID"]

    with st.form("ticket_form"):
        cid = st.selectbox("Customer ID", ids)
        text = st.text_area("Complaint")
        save = st.form_submit_button("Save ticket")
    if save:
        if not text.strip():
            st.warning("Please type the complaint.")
        else:
            try:
                with st.spinner("Reading the complaint..."):
                    result = services.add_ticket(cid, text.strip())
            except OSError:
                st.error("The sentiment model could not be loaded. Connect to the "
                         "internet once so it can download, then try again.")
            else:
                st.success("Ticket saved.")
                a, b, c = st.columns(3)
                a.metric("Category", result["category"])
                b.metric("Sentiment", result["sentiment"])
                c.metric("Priority", result["priority"])

    st.subheader("All tickets")
    tickets = services.get_tickets()
    a, b = st.columns(2)
    status = a.selectbox("Status", ["all", "open", "closed"])
    category = b.selectbox("Category", ["all"] + CATEGORIES)
    if status != "all":
        tickets = tickets[tickets["status"] == status]
    if category != "all":
        tickets = tickets[tickets["category"] == category]

    if tickets.empty:
        st.info("No tickets found.")
        return
    # open first, then high, medium, low, newest first
    tickets = (tickets.assign(o=tickets["status"] != "open",
                              p=tickets["priority"].map(PRIORITY_ORDER))
               .sort_values(["o", "p", "id"], ascending=[True, True, False])
               .drop(columns=["o", "p"]))
    styled = tickets.style.map(
        lambda v: f"color: {LEVEL_COLORS.get(v, 'inherit')}; font-weight: bold",
        subset=["priority"])
    st.dataframe(styled, hide_index=True, width="stretch")

    open_tickets = tickets[tickets["status"] == "open"]
    if not open_tickets.empty:
        labels = {int(t.id): f"#{t.id} | {t.customerID} | {t.text[:60]}"
                  for t in open_tickets.itertuples()}
        ticket_id = st.selectbox("Ticket to close", list(labels), format_func=labels.get)
        if st.button("Close ticket"):
            services.close_ticket(ticket_id)
            flash(f"Ticket #{ticket_id} closed.")


def churn_page():
    st.title("Churn Analysis")
    customers = services.get_customers()
    high = customers[customers["risk"] >= 0.6].sort_values("risk", ascending=False)
    st.subheader(f"High-risk customers ({len(high)})")
    risk_table(high)
    factor_chart()
    st.subheader("Model comparison")
    st.dataframe(MODEL_RESULTS, hide_index=True, width="stretch")
    st.caption("Tested on 20% of the data that the models did not see during training.")


# ---------- menu ----------
def all_customers():
    st.title("All Customers")
    risk_table(services.get_customers().sort_values("risk", ascending=False).head(500))
    st.caption("Showing the 500 highest-risk customers.")


def revenue_report():
    st.title("Revenue at Risk")
    df = services.get_customers()
    df["revenue_at_risk"] = df["risk"] * df["MonthlyCharges"]
    st.metric("Expected monthly revenue at risk", f"${df['revenue_at_risk'].sum():,.0f}")
    top = df.nlargest(20, "revenue_at_risk")[
        ["customerID", "Contract", "MonthlyCharges", "risk", "revenue_at_risk"]]
    st.dataframe(top, hide_index=True, width="stretch")
    st.download_button("Download report", top.to_csv(index=False), "revenue_at_risk.csv")


def complaint_report():
    st.title("Complaint Summary")
    t = services.get_tickets()
    if t.empty:
        st.info("No tickets yet.")
        return
    a, b = st.columns(2)
    a.plotly_chart(px.pie(t, names="category", title="Category", hole=0.5), width="stretch")
    b.plotly_chart(px.pie(t, names="sentiment", title="Sentiment", hole=0.5), width="stretch")
    st.download_button("Download tickets", t.to_csv(index=False), "tickets.csv")


if not services.DB.exists():
    st.error("Database not found. Run `python load_data.py` first, then refresh.")
    st.stop()


def page(source, title, icon, **kwargs):
    return st.Page(source, title=title, icon=f":material/{icon}:", **kwargs)


nav = st.navigation({
    "Overview": [page(dashboard, "Dashboard", "dashboard", default=True)],
    "Customers": [page(all_customers, "All Customers", "group"),
                  page(customers_page, "Customer Profile", "person")],
    "Support": [page(tickets_page, "Tickets", "support_agent")],
    "Intelligence": [page(churn_page, "Churn Analysis", "trending_down"),
                     page("pages/What_If.py", "What-If", "tune"),
                     page("pages/AI_Agent.py", "AI Agent", "smart_toy")],
    "Reports": [page(revenue_report, "Revenue at Risk", "payments"),
                page(complaint_report, "Complaint Summary", "pie_chart")],
})
if "flash" in st.session_state:
    st.success(st.session_state.pop("flash"))
style.apply()
nav.run()
