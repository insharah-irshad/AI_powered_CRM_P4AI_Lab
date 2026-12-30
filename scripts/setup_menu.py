from pathlib import Path

MENU = '''# ---------- menu ----------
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
'''

app = Path("app/app.py")
code = app.read_text(encoding="utf-8-sig")
code = code.split("# ---------- menu ----------")[0] + MENU
code = code.replace("[0.842, 0.842, 0.845]", "[0.842, 0.842, 0.840]")
app.write_text(code, encoding="utf-8")

style = Path("app/style.py")
css = style.read_text(encoding="utf-8-sig")
if "stSidebarNavLink" not in css:
    extra = '''[data-testid="stSidebarNavLink"] { border-radius:10px; transition:all .2s; }
[data-testid="stSidebarNavLink"]:hover { transform:translateX(5px); }
[data-testid="stSidebarNavLink"][aria-current="page"] {
  background:linear-gradient(90deg,#7c3aed,#0891b2); }
</style>'''
    style.write_text(css.replace("</style>", extra), encoding="utf-8")
print("menu updated")
