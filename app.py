
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Configure application
st.set_page_config(
    page_title="Customer Retention Platform",
    page_icon="📊",
    layout="wide"
)

# Project paths
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "balanced_logistic_churn_model.pkl"

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

# Load cleaned customer dataset
@st.cache_data
def load_customer_data():
    data_path = BASE_DIR / "data" / "processed" / "telco_customer_churn_cleaned.csv"
    return pd.read_csv(data_path)

df = load_customer_data()

# Application heading
st.title("Customer Retention Platform")
st.write(
    "Predict customer churn and identify customers "
    "who may need retention support."
)

st.success("Machine learning model loaded successfully!")

st.divider()

# Customer prediction section
st.header("Customer Churn Prediction")
st.write("Enter the customer's details below.")

# Customer information form
with st.form("customer_prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        gender = st.selectbox("Gender", ["Female", "Male"])
        senior_citizen = st.selectbox("Senior Citizen", [0, 1])
        partner = st.selectbox("Partner", ["Yes", "No"])
        dependents = st.selectbox("Dependents", ["Yes", "No"])
        tenure = st.number_input(
            "Tenure (Months)", min_value=0, max_value=100, value=12
        )
        phone_service = st.selectbox("Phone Service", ["Yes", "No"])
        multiple_lines = st.selectbox(
            "Multiple Lines", ["Yes", "No", "No phone service"]
        )
        internet_service = st.selectbox(
            "Internet Service", ["DSL", "Fiber optic", "No"]
        )
        online_security = st.selectbox(
            "Online Security", ["Yes", "No", "No internet service"]
        )
        online_backup = st.selectbox(
            "Online Backup", ["Yes", "No", "No internet service"]
        )

    with col2:
        device_protection = st.selectbox(
            "Device Protection", ["Yes", "No", "No internet service"]
        )
        tech_support = st.selectbox(
            "Tech Support", ["Yes", "No", "No internet service"]
        )
        streaming_tv = st.selectbox(
            "Streaming TV", ["Yes", "No", "No internet service"]
        )
        streaming_movies = st.selectbox(
            "Streaming Movies", ["Yes", "No", "No internet service"]
        )
        contract = st.selectbox(
            "Contract", ["Month-to-month", "One year", "Two year"]
        )
        paperless_billing = st.selectbox(
            "Paperless Billing", ["Yes", "No"]
        )
        payment_method = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )
        monthly_charges = st.number_input(
            "Monthly Charges", min_value=0.0, value=70.0
        )
        total_charges = st.number_input(
            "Total Charges", min_value=0.0, value=840.0
        )

    submitted = st.form_submit_button("Predict Customer Churn")

    if submitted:

        customer_data = pd.DataFrame([{
            "gender": gender,
            "SeniorCitizen": senior_citizen,
            "Partner": partner,
            "Dependents": dependents,
            "tenure": tenure,
            "PhoneService": phone_service,
            "MultipleLines": multiple_lines,
            "InternetService": internet_service,
            "OnlineSecurity": online_security,
            "OnlineBackup": online_backup,
            "DeviceProtection": device_protection,
            "TechSupport": tech_support,
            "StreamingTV": streaming_tv,
            "StreamingMovies": streaming_movies,
            "Contract": contract,
            "PaperlessBilling": paperless_billing,
            "PaymentMethod": payment_method,
            "MonthlyCharges": monthly_charges,
            "TotalCharges": total_charges
        }])

        prediction = model.predict(customer_data)[0]
        probability = model.predict_proba(customer_data)[0][1]

        # Prediction Result
        st.divider()
        st.subheader("Prediction Result")

        if prediction == "Yes":
            st.error("This customer is predicted to churn.")
        else:
            st.success("This customer is predicted to stay.")

        st.metric(
            "Predicted Churn Probability",
            f"{probability:.2%}"
        )

        # Customer Risk Summary
        st.subheader("Customer Risk Summary")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Monthly Charges", f"${monthly_charges:.2f}")

        with col2:
            st.metric("Customer Tenure", f"{tenure} Months")

        with col3:
            st.metric("Contract Type", contract)

        st.progress(float(probability))

        # Retention Recommendations
        st.divider()
        st.subheader("Retention Recommendations")

        if probability >= 0.70:
            st.error("High Churn Risk")

            st.write("Recommended Actions:")

            st.markdown("""
            - Contact the customer through a personalized call.
            - Offer suitable discounts or loyalty benefits.
            - Explain the benefits of long-term contracts.
            - Review customer complaints and service issues.
            - Provide dedicated customer support.
            """)

        elif probability >= 0.40:
            st.warning("Moderate Churn Risk")

            st.write("Recommended Actions:")

            st.markdown("""
            - Send a personalized customer engagement message.
            - Check customer satisfaction.
            - Share relevant service benefits.
            - Monitor customer activity regularly.
            """)

        else:
            st.success("Low Churn Risk")

            st.write("Recommended Actions:")

            st.markdown("""
            - Continue regular customer engagement.
            - Share loyalty rewards and benefits.
            - Maintain consistent service quality.
            """)


# Customer Analytics Dashboard
st.divider()
st.header("Customer Analytics Dashboard")

st.write(
    "Explore customer data and understand overall churn patterns."
)

# Calculate customer statistics
total_customers = len(df)

churned_customers = (df["Churn"] == "Yes").sum()

retained_customers = (df["Churn"] == "No").sum()

churn_rate = (churned_customers / total_customers) * 100

# Display customer metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Customers", f"{total_customers:,}")

with col2:
    st.metric("Churned Customers", f"{churned_customers:,}")

with col3:
    st.metric("Retained Customers", f"{retained_customers:,}")

with col4:
    st.metric("Overall Churn Rate", f"{churn_rate:.2f}%")

# Churn Distribution Analysis
st.divider()
st.subheader("Customer Churn Distribution")

churn_counts = df["Churn"].value_counts().reset_index()
churn_counts.columns = ["Customer Status", "Number of Customers"]

col1, col2 = st.columns(2)

with col1:
    st.write("Customer Churn Count")

    st.bar_chart(
        churn_counts,
        x="Customer Status",
        y="Number of Customers"
    )

with col2:
    st.write("Customer Churn Percentage")

    churn_percentage = (
        df["Churn"].value_counts(normalize=True) * 100
    ).reset_index()

    churn_percentage.columns = ["Customer Status", "Percentage"]

    st.bar_chart(
        churn_percentage,
        x="Customer Status",
        y="Percentage"
    )

# Contract-wise Churn Analysis
st.divider()
st.subheader("Contract-wise Churn Analysis")

contract_churn = (
    df.groupby("Contract")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Percentage")
)

contract_churn = contract_churn.sort_values(
    by="Churn Percentage",
    ascending=False
)

st.write("Churn percentage across different contract types")

st.bar_chart(
    contract_churn,
    x="Contract",
    y="Churn Percentage"
)

st.dataframe(
    contract_churn,
    hide_index=True,
    width="stretch"
)

# Tenure-wise Churn Analysis
st.divider()
st.subheader("Tenure-wise Churn Analysis")

def categorize_tenure(months):
    if months <= 12:
        return "New Customers (0-12 Months)"
    elif months <= 36:
        return "Medium-term Customers (13-36 Months)"
    else:
        return "Long-term Customers (Above 36 Months)"

df["Tenure Group"] = df["tenure"].apply(categorize_tenure)

tenure_churn = (
    df.groupby("Tenure Group")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Percentage")
)

st.write("Churn percentage across customer tenure groups")

st.bar_chart(
    tenure_churn,
    x="Tenure Group",
    y="Churn Percentage"
)

st.dataframe(
    tenure_churn,
    hide_index=True,
    width="stretch"
)

# Monthly Charges-wise Churn Analysis
st.divider()
st.subheader("Monthly Charges-wise Churn Analysis")

df["Monthly Charges Group"] = pd.cut(
    df["MonthlyCharges"],
    bins=[0, 3
          , 70, float("inf")],
    labels=["Low Charges ($0-$35)", "Medium Charges ($35-$70)", "High Charges (Above $70)"],
    include_lowest=True
)

charges_churn = (
    df.groupby("Monthly Charges Group", observed=False)["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Percentage")
)

st.write("Churn percentage across monthly charge groups")

st.bar_chart(
    charges_churn,
    x="Monthly Charges Group",
    y="Churn Percentage"
)

st.dataframe(
    charges_churn,
    hide_index=True,
    width="stretch"
)

# Payment Method-wise Churn Analysis
st.divider()
st.subheader("Payment Method-wise Churn Analysis")

payment_churn = (
    df.groupby("PaymentMethod")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Percentage")
)

payment_churn = payment_churn.sort_values(
    by="Churn Percentage",
    ascending=False
)

st.write("Churn percentage across different payment methods")

st.bar_chart(
    payment_churn,
    x="PaymentMethod",
    y="Churn Percentage"
)

st.dataframe(
    payment_churn,
    hide_index=True,
    width="stretch"
)

# Payment Method-wise Churn Analysis
st.divider()
st.subheader("Payment Method-wise Churn Analysis")

payment_churn = (
    df.groupby("PaymentMethod")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Percentage")
)

payment_churn = payment_churn.sort_values(
    by="Churn Percentage",
    ascending=False
)

st.write("Churn percentage across different payment methods")

st.bar_chart(
    payment_churn,
    x="PaymentMethod",
    y="Churn Percentage"
)

st.dataframe(
    payment_churn,
    hide_index=True,
    width="stretch"
)

# Internet Service-wise Churn Analysis
st.divider()
st.subheader("Internet Service-wise Churn Analysis")

internet_churn = (
    df.groupby("InternetService")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Percentage")
)

internet_churn = internet_churn.sort_values(
    by="Churn Percentage",
    ascending=False
)

st.write("Churn percentage across internet service types")

st.bar_chart(
    internet_churn,
    x="InternetService",
    y="Churn Percentage"
)

st.dataframe(
    internet_churn,
    hide_index=True,
    width="stretch"
)

# Additional Service-wise Churn Analysis
st.divider()
st.subheader("Additional Service-wise Churn Analysis")

service_features = [
    "OnlineSecurity",
    "TechSupport",
    "OnlineBackup",
    "DeviceProtection"
]

service_churn_data = []

for feature in service_features:

    churn_rates = (
        df.groupby(feature)["Churn"]
        .apply(lambda x: (x == "Yes").mean() * 100)
        .reset_index()
    )

    for _, row in churn_rates.iterrows():
        service_churn_data.append({
            "Service": feature,
            "Service Status": row[feature],
            "Churn Percentage": row["Churn"]
        })

service_churn = pd.DataFrame(service_churn_data)

st.write("Churn percentage based on additional customer services")

st.dataframe(
    service_churn,
    hide_index=True,
    width="stretch"
)

# Customer Retention Insights
st.divider()
st.header("Customer Retention Insights")

st.write(
    "Key findings generated from customer churn analysis."
)

# Identify highest churn contract
highest_contract = contract_churn.iloc[0]

# Identify highest churn payment method
highest_payment = payment_churn.iloc[0]

# Identify highest churn internet service
highest_internet = internet_churn.iloc[0]

# Display key insights
col1, col2, col3 = st.columns(3)

with col1:
    st.info(
        f"**Contract Insight**\n\n"
        f"{highest_contract['Contract']} customers "
        f"have the highest churn rate of "
        f"{highest_contract['Churn Percentage']:.2f}%."
    )

with col2:
    st.info(
        f"**Payment Insight**\n\n"
        f"{highest_payment['PaymentMethod']} customers "
        f"have the highest churn rate of "
        f"{highest_payment['Churn Percentage']:.2f}%."
    )

with col3:
    st.info(
        f"**Internet Service Insight**\n\n"
        f"{highest_internet['InternetService']} customers "
        f"have the highest churn rate of "
        f"{highest_internet['Churn Percentage']:.2f}%."
    )

# Customer Dataset Preview
st.divider()
st.header("Customer Dataset Preview")

st.write(
    "Explore customer records from the cleaned Telco Customer Churn dataset."
)

with st.expander("View Customer Dataset"):

    st.dataframe(
        df,
        width="stretch",
        hide_index=True
    )

    st.write(f"Total Records: {len(df):,}")

    st.write(f"Total Columns: {len(df.columns)}")

# Customer Search
st.divider()
st.header("Customer Search")

st.write("Search for a customer using their Customer ID.")

customer_id = st.text_input(
    "Enter Customer ID",
    placeholder="Example: 7590-VHVEG"
)

if customer_id:

    customer_result = df[
        df["customerID"].str.strip().str.lower()
        == customer_id.strip().lower()
    ]

    if not customer_result.empty:

        st.success("Customer record found!")

        st.dataframe(
            customer_result,
            width="stretch",
            hide_index=True
        )

    else:
        st.warning("No customer found with this Customer ID.")

# Customer Churn Summary
st.divider()
st.header("Customer Churn Summary")

if customer_id and not customer_result.empty:

    customer = customer_result.iloc[0]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Customer Tenure", f"{customer['tenure']} Months")

    with col2:
        st.metric("Monthly Charges", f"${customer['MonthlyCharges']:.2f}")

    with col3:
        st.metric("Total Charges", f"${customer['TotalCharges']:.2f}")
            # Customer Churn Status Indicator
    st.write("**Actual Customer Churn Status**")

    if customer["Churn"] == "Yes":
        st.error("This customer has churned.")
    else:
        st.success("This customer is currently retained.")

    st.write("**Customer Profile**")

    profile = pd.DataFrame({
        "Detail": [
            "Contract",
            "Internet Service",
            "Payment Method",
            "Online Security",
            "Tech Support",
            "Customer Status"
        ],
        "Value": [
            customer["Contract"],
            customer["InternetService"],
            customer["PaymentMethod"],
            customer["OnlineSecurity"],
            customer["TechSupport"],
            "Churned" if customer["Churn"] == "Yes" else "Retained"
        ]
    })

    st.dataframe(
        profile,
        width="stretch",
        hide_index=True
    )

# Gender-wise Churn Analysis
st.divider()
st.subheader("Gender-wise Churn Analysis")

gender_churn = (
    df.groupby("gender")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Percentage")
)

gender_churn = gender_churn.sort_values(
    by="Churn Percentage",
    ascending=False
)

st.write("Churn percentage across different gender groups")

st.bar_chart(
    gender_churn,
    x="gender",
    y="Churn Percentage"
)

st.dataframe(
    gender_churn,
    hide_index=True,
    width="stretch"
)

# Senior Citizen-wise Churn Analysis
st.divider()
st.subheader("Senior Citizen-wise Churn Analysis")

senior_churn = (
    df.groupby("SeniorCitizen")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Percentage")
)

senior_churn["Customer Category"] = senior_churn[
    "SeniorCitizen"
].map({
    0: "Non-Senior Citizens",
    1: "Senior Citizens"
})

st.write("Churn percentage across senior citizen categories")

st.bar_chart(
    senior_churn,
    x="Customer Category",
    y="Churn Percentage"
)

st.dataframe(
    senior_churn[
        ["Customer Category", "Churn Percentage"]
    ],
    hide_index=True,
    width="stretch"
)

# Partner-wise Churn Analysis
st.divider()
st.subheader("Partner-wise Churn Analysis")

partner_churn = (
    df.groupby("Partner")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Percentage")
)

partner_churn = partner_churn.sort_values(
    by="Churn Percentage",
    ascending=False
)

st.write("Churn percentage based on customer partner status")

st.bar_chart(
    partner_churn,
    x="Partner",
    y="Churn Percentage"
)

st.dataframe(
    partner_churn,
    hide_index=True,
    width="stretch"
)

# Dependents-wise Churn Analysis
st.divider()
st.subheader("Dependents-wise Churn Analysis")

dependents_churn = (
    df.groupby("Dependents")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Percentage")
)

dependents_churn = dependents_churn.sort_values(
    by="Churn Percentage",
    ascending=False
)

st.write("Churn percentage based on customer dependents")

st.bar_chart(
    dependents_churn,
    x="Dependents",
    y="Churn Percentage"
)

st.dataframe(
    dependents_churn,
    hide_index=True,
    width="stretch"
)

# Machine Learning Model Performance
st.divider()
st.header("Machine Learning Model Performance")

st.write(
    "Evaluation results of the Balanced Logistic Regression model "
    "on the test dataset."
)

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("Accuracy", "73.81%")

with col2:
    st.metric("Precision", "50.43%")

with col3:
    st.metric("Recall", "78.34%")

with col4:
    st.metric("F1-Score", "61.36%")

with col5:
    st.metric("ROC-AUC", "84.16%")

st.info(
    "The model achieves 78.34% recall, indicating that it identifies "
    "a substantial proportion of customers who actually churned. "
    "Its precision of 50.43% also means some customers predicted "
    "to churn may actually stay."
)

# Model Performance Interpretation
st.divider()
st.subheader("Understanding Model Performance")

performance_details = pd.DataFrame({
    "Evaluation Metric": [
        "Accuracy",
        "Precision",
        "Recall",
        "F1-Score",
        "ROC-AUC"
    ],
    "Interpretation": [
        "Percentage of all predictions that were correct.",
        "How often churn predictions were actually correct.",
        "How many actual churn customers the model identified.",
        "Balance between precision and recall.",
        "Ability to distinguish between churn and non-churn customers."
    ]
})

st.dataframe(
    performance_details,
    width="stretch",
    hide_index=True
)

# Project Overview
st.divider()
st.header("Project Overview")

st.write(
    "The Customer Retention Platform is a machine learning-based "
    "application developed to analyse customer churn and support "
    "customer retention decisions."
)

st.subheader("Key Platform Features")

features = [
    "Customer churn prediction using Balanced Logistic Regression.",
    "Customer risk classification and retention recommendations.",
    "Customer analytics and churn pattern visualizations.",
    "Customer search using Customer ID.",
    "Individual customer churn summaries.",
    "Machine learning model performance evaluation."
]

for feature in features:
    st.markdown(f"- {feature}")

st.subheader("Technology Stack")

st.write(
    "Python | Pandas | NumPy | Scikit-learn | "
    "Streamlit | Matplotlib | Seaborn | Plotly"
)

