import streamlit as st
from prediction_helper import predict

st.set_page_config(page_title="Lauki Finance: Credit Risk Modelling", page_icon="📊", layout="wide")

# ----------------- Custom CSS -------------------
st.markdown("""
<style>
    .main {
        background-color: #f4f6f9;
        padding: 20px;
    }
    .stButton>button {
        background-color: #0066cc;
        color: white;
        font-weight: 600;
        padding: 12px 24px;
        border-radius: 6px;
        border: none;
    }
    .stButton>button:hover {
        background-color: #004a99;
    }
    .title {
        text-align: center;
        font-size: 40px;
        font-weight: bold;
        color: #1f2e4a;
        margin-top: 20px;
        margin-bottom: 30px;
    }
    .footer {
        position: fixed;
        bottom: 0;
        width: 100%;
        background-color: #e9ecef;
        text-align: center;
        padding: 12px;
        color: #495057;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

# ----------------- Title ------------------------
st.markdown('<div class="title">📊 Lauki Finance: Credit Risk Modelling</div>', unsafe_allow_html=True)

# ----------------- Input Section ----------------
st.subheader("Client Information")
col1, col2, col3 = st.columns(3)
with col1:
    age = st.number_input('Age', min_value=18, max_value=100, value=28)
with col2:
    income = st.number_input('Annual Income (₹)', min_value=0, value=1200000)
with col3:
    loan_amount = st.number_input('Loan Amount (₹)', min_value=0, value=2560000)

loan_to_income_ratio = loan_amount / income if income > 0 else 0

col4, col5, col6 = st.columns(3)
with col4:
    loan_tenure_months = st.number_input('Loan Tenure (Months)', min_value=0, value=36)
with col5:
    avg_dpd_per_delinquency = st.number_input('Average DPD', min_value=0, value=20)
with col6:
    num_open_accounts = st.selectbox('Open Loan Accounts', [1, 2, 3, 4], index=1)

st.subheader("Behavioral & Credit Metrics")
col7, col8, col9 = st.columns(3)
with col7:
    delinquency_ratio = st.slider('Delinquency Ratio (%)', 0, 100, 30)
with col8:
    credit_utilization_ratio = st.slider('Credit Utilization (%)', 0, 100, 30)
with col9:
    st.metric(label="Loan to Income Ratio", value=f"{loan_to_income_ratio:.2f}")

st.subheader("Loan Details")
col10, col11, col12 = st.columns(3)
with col10:
    residence_type = st.selectbox('Residence Type', ['Owned', 'Rented', 'Mortgage'])
with col11:
    loan_purpose = st.selectbox('Loan Purpose', ['Education', 'Home', 'Auto', 'Personal'])
with col12:
    loan_type = st.selectbox('Loan Type', ['Unsecured', 'Secured'])

# ----------------- Prediction Button ----------------
st.markdown("---")
centered_col = st.columns([1, 2, 1])[1]
with centered_col:
    if st.button('🔍 Calculate Credit Risk'):
        probability, credit_score, rating = predict(
            age, income, loan_amount, loan_tenure_months, avg_dpd_per_delinquency,
            delinquency_ratio, credit_utilization_ratio, num_open_accounts,
            residence_type, loan_purpose, loan_type
        )

        st.success("✅ Prediction Completed!")

        result_cols = st.columns(3)
        result_cols[0].metric("Default Probability", f"{probability:.2%}")
        result_cols[1].metric("Credit Score", f"{credit_score}")
        result_cols[2].metric("Credit Rating", f"{rating}")
