import pandas as pd
import plotly.express as px
import streamlit as st
from ml import churn

st.set_page_config(page_title="AI CRM", layout="wide")

@st.cache_data
def load():
    df = pd.read_csv(churn.ROOT / "data" / "telco.csv")
    df["risk"] = churn.model.predict_proba(churn._prepare(df))[:, 1]
    return df

df = load()
page = st.sidebar.radio("Menu", ["Dashboard", "Customer", "Tickets"])

if page == "Dashboard":
    st.title("Dashboard")
    a, b = st.columns(2)
    a.metric("Customers", len(df))
    b.metric("High risk (60%+)", int((df["risk"] >= 0.6).sum()))
    factors = churn.overall_factors()
    st.plotly_chart(px.bar(x=list(factors), y=list(factors.values()),
                           labels={"x": "Factor", "y": "Average influence on risk"}))
    st.subheader("Highest-risk customers")
    st.dataframe(df.nlargest(10, "risk")[["customerID", "Contract", "tenure", "risk"]])

elif page == "Tickets":
    import services
    st.title("Support Tickets")
    cid = st.selectbox("Customer ID", df["customerID"])
    text = st.text_area("Complaint")
    if st.button("Save ticket"):
        if text.strip():
            result = services.add_ticket(cid, text)
            a, b, c = st.columns(3)
            a.metric("Category", result["category"])
            b.metric("Sentiment", result["sentiment"])
            c.metric("Priority", result["priority"])
        else:
            st.warning("Please type the complaint.")
    st.subheader("All tickets")
    st.dataframe(services.get_tickets())

else:
    st.title("Customer")
    cid = st.selectbox("Customer ID", df["customerID"])
    score, reasons = churn.predict(df[df["customerID"] == cid].iloc[0].to_dict())
    st.metric("Likely to leave (estimate)", f"{score:.0%}")
    for reason in reasons:
        st.write("-", reason)
    st.subheader("Suggested action")
    if score >= 0.6:
        st.write("Call this customer this week and consider a retention offer.")
    elif score >= 0.3:
        st.write("Follow up and ask about any problems.")
    else:
        st.write("No urgent action needed.")