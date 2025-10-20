import streamlit as st
import pandas as pd
import joblib
age = st.number_input("Age", min_value=18, max_value=100, value=30)
gender = st.selectbox("Gender", ["Male", "Female"])
tenure = st.number_input("Tenure (months)", min_value=0, max_value=120, value=12)
usage_frequency = st.number_input("Usage Frequency", min_value=0.0, max_value=100.0, value=10.0)
support_calls = st.number_input("Support Calls", min_value=0, max_value=50, value=2)
payment_delay = st.number_input("Payment Delay (days)", min_value=0, max_value=60, value=5)
subscription_type = st.selectbox("Subscription Type", ["Basic", "Standard", "Premium"])
contract_length = st.number_input("Contract Length (months)", min_value=0, max_value=60, value=12)
total_spend = st.number_input("Total Spend ($)", min_value=0.0, max_value=10000.0, value=500.0)

# Convert categorical to numeric
gender_dict = {"Male": 0, "Female": 1}
subscription_dict = {"Basic": 0, "Standard": 1, "Premium": 2}

input_data = pd.DataFrame({
    'Age': [age],
    'Gender': [gender_dict[gender]],
    'Tenure': [tenure],
    'Usage Frequency': [usage_frequency],
    'Support Calls': [support_calls],
    'Payment Delay': [payment_delay],
    'Subscription Type': [subscription_dict[subscription_type]],
    'Contract Length': [contract_length],
    'Total Spend': [total_spend]
})

# Scale input
input_scaled = scaler.transform(input_data)

# Predict churn
if st.button("Predict"):
    prediction = model.predict(input_scaled)
    churn_prob = model.predict_proba(input_scaled)[0][1]

    if prediction[0] == 1:
        st.error(f"⚠️ This customer is likely to CHURN. (Probability: {churn_prob:.2f})")
    else:
        st.success(f"✅ This customer is likely to STAY. (Probability: {churn_prob:.2f})")
