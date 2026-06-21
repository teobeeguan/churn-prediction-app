# app.py  →  streamlit run app.py
import streamlit as st, requests

N8N_WEBHOOK = "https://teobeeguan2026.app.n8n.cloud/webhook/retention"   # production URL

st.title("Smart Customer Retention Assistant")
name    = st.text_input("Customer name", "Jane Tan")
tenure  = st.slider("Tenure (months)", 1, 72, 6)
monthly = st.number_input("Monthly charges (RM)", 20.0, 200.0, 95.0)
tickets = st.number_input("Support tickets (90 days)", 0, 20, 4)
contract = st.selectbox("Contract", ["Month-to-month", "Annual"])

if st.button("Analyze & recommend"):
    payload = {"name": name, "tenure": tenure, "monthly_charges": monthly,
               "support_tickets": tickets,
               "annual_contract": 1 if contract == "Annual" else 0}
    d = requests.post(N8N_WEBHOOK, json=payload, timeout=60).json()

    st.metric("Churn probability", f"{d['churn_probability']*100:.0f}%")
    st.subheader(f"Risk tier: {d['risk_tier']}")
    st.write(f"**Recommended offer:** {d['recommended_offer']}")
    st.text_area("Draft outreach message", d["draft_message"], height=160)