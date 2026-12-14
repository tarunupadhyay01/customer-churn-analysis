import pandas as pd
import streamlit as st

URL = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"


@st.cache_data
def load_data():
    df = pd.read_csv(URL)
    df["Left"] = (df["Churn"] == "Yes") * 100
    return df


df = load_data()

st.title("Customer Churn Analysis")
st.caption("IBM Telco sample data. Yeh associations hain, proven causes nahi.")

a, b, c = st.columns(3)
a.metric("Customers", f"{len(df):,}")
b.metric("Churned", f"{(df['Churn'] == 'Yes').sum():,}")
c.metric("Churn rate", f"{df['Left'].mean():.1f}%")

options = {
    "Contract": "Contract",
    "Internet service": "InternetService",
    "Payment method": "PaymentMethod",
    "Tech support": "TechSupport",
    "Senior citizen (1 = haan)": "SeniorCitizen",
}
choice = st.selectbox("Churn kis hisaab se dekhna hai?", list(options))
rate = df.groupby(options[choice])["Left"].mean().round(1)
st.subheader("Churn rate (%)")
st.bar_chart(rate)
st.dataframe(rate.rename("Churn %"))
