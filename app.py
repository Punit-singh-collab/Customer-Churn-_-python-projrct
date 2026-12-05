import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Customer Churn Analysis", layout="wide")

@st.cache_data
def load_and_clean_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["TotalCharges"] = df["TotalCharges"].replace(" ", "0").astype(float)
    df["SeniorCitizenType"] = np.where(df["SeniorCitizen"] == 0, "No", "Yes")
    return df

st.title("📊 Customer Churn Data Analysis Dashboard")
st.markdown("Interactive exploration of customer demographics, tenure, billing, and churn drivers.")

# Data source option (defaults to your Colab CSV path, with optional upload)
uploaded_file = st.sidebar.file_uploader("Upload CSV (optional)", type=["csv"])
data_path = uploaded_file if uploaded_file is not None else "/content/Customer Churn (1).csv"

try:
    df = load_and_clean_data(data_path)
except FileNotFoundError:
    st.error("File `/content/Customer Churn (1).csv` not found. Please upload the CSV in the sidebar.")
    st.stop()

# Sidebar filters
st.sidebar.header("Filters")
contract_options = ["All"] + sorted(df["Contract"].dropna().unique().tolist())
selected_contract = st.sidebar.selectbox("Contract Type", contract_options)

senior_options = ["All", "No", "Yes"]
selected_senior = st.sidebar.selectbox("Senior Citizen", senior_options)

internet_options = ["All"] + sorted(df["InternetService"].dropna().unique().tolist())
selected_internet = st.sidebar.selectbox("Internet Service", internet_options)

filtered_df = df.copy()
if selected_contract != "All":
    filtered_df = filtered_df[filtered_df["Contract"] == selected_contract]
if selected_senior != "All":
    filtered_df = filtered_df[filtered_df["SeniorCitizenType"] == selected_senior]
if selected_internet != "All":
    filtered_df = filtered_df[filtered_df["InternetService"] == selected_internet]

# Top KPIs
total_customers = len(filtered_df)
churned_count = (filtered_df["Churn"] == "Yes").sum()
churn_rate = (churned_count / total_customers * 100) if total_customers > 0 else 0.0
avg_monthly = filtered_df["MonthlyCharges"].mean() if total_customers > 0 else 0.0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Churned Customers", f"{churned_count:,}")
col3.metric("Churn Rate", f"{churn_rate:.1f}%")
col4.metric("Avg. Monthly Charges", f"${avg_monthly:.2f}")

st.divider()

if total_customers == 0:
    st.warning("No records match the selected filters.")
    st.stop()

# Row 1: Churn Distribution (Bar & Pie)
st.subheader("1. Overall Churn Distribution")
c1, c2 = st.columns(2)

with c1:
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.countplot(data=filtered_df, x="Churn", ax=ax)
    ax.set_title("Churn Count")
    ax.set_ylabel("Customers")
    st.pyplot(fig)
    plt.close(fig)

with c2:
    fig, ax = plt.subplots(figsize=(6, 4))
    churn_counts = filtered_df["Churn"].value_counts()
    ax.pie(
        churn_counts.values,
        labels=churn_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )
    ax.set_title("Churn Percentage")
    st.pyplot(fig)
    plt.close(fig)

st.divider()

# Row 2: Senior Citizen Churn Heatmap & Tenure Histogram
st.subheader("2. Senior Citizen Impact & Tenure Distribution")
c3, c4 = st.columns(2)

with c3:
    ct = pd.crosstab(filtered_df["SeniorCitizenType"], filtered_df["Churn"], normalize="index") * 100
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.heatmap(ct, annot=True, fmt=".1f", cmap="YlGnBu", ax=ax)
    ax.set_title("Churn Rate (%) by Senior Citizen Status")
    ax.set_ylabel("Senior Citizen")
    st.pyplot(fig)
    plt.close(fig)

with c4:
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.histplot(data=filtered_df, x="tenure", bins=35, hue="Churn", multiple="stack", ax=ax)
    ax.set_title("Tenure Distribution by Churn")
    ax.set_xlabel("Tenure (Months)")
    st.pyplot(fig)
    plt.close(fig)

st.divider()

# Row 3: Contract Type, Payment Method, and TotalCharges KDE
st.subheader("3. Contract, Payment Method & Total Charges")
c5, c6 = st.columns(2)

with c5:
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.countplot(data=filtered_df, x="Contract", hue="Churn", ax=ax)
    ax.set_title("Churn by Contract Type")
    plt.xticks(rotation=15)
    st.pyplot(fig)
    plt.close(fig)

with c6:
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.kdeplot(data=filtered_df, x="TotalCharges", hue="Churn", fill=True, ax=ax)
    ax.set_title("TotalCharges Density by Churn")
    st.pyplot(fig)
    plt.close(fig)

fig, ax = plt.subplots(figsize=(10, 4))
sns.countplot(data=filtered_df, x="PaymentMethod", hue="Churn", ax=ax)
ax.set_title("Churn by Payment Method")
plt.xticks(rotation=20)
st.pyplot(fig)
plt.close(fig)

# Optional raw data preview
with st.expander("Preview Filtered Dataset"):
    st.dataframe(filtered_df.head(100), use_container_width=True)
