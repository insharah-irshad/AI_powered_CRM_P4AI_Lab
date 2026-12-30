from pathlib import Path

NEW = '''def dashboard():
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


'''

app = Path("app/app.py")
code = app.read_text(encoding="utf-8-sig")
start = code.index("def dashboard():")
end = code.index("def tickets_page():")
code = code[:start] + NEW + code[end:]
if "plotly.graph_objects" not in code:
    code = code.replace("import plotly.express as px",
                        "import plotly.express as px\nimport plotly.graph_objects as go")
app.write_text(code, encoding="utf-8")
print("redesigned")
