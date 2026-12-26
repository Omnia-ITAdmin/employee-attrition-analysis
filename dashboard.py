import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(
    page_title="Employee Attrition Dashboard",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("📊 Employee Attrition Analysis Dashboard")

st.markdown("""
### HR Analytics
An interactive dashboard to explore employee attrition patterns.
""")

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("employee-attrition.csv")
    return df

df = load_data()

# Display dataset information
st.subheader("Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Employees", len(df))
col2.metric("Employees Stayed", (df["Attrition"] == "No").sum())
col3.metric("Employees Left", (df["Attrition"] == "Yes").sum())

attrition_rate = (df["Attrition"] == "Yes").mean() * 100

col4.metric("Attrition Rate", f"{attrition_rate:.1f}%")

st.success("Dataset loaded successfully!")


# Attrition by Department
st.subheader("Attrition by Department")

dept_attrition = df.groupby("Department")["Attrition"].apply(
    lambda x: (x == "Yes").mean() * 100
)

st.bar_chart(dept_attrition)


# Attrition by Overtime
st.subheader("Attrition by Overtime")

overtime_attrition = df.groupby("OverTime")["Attrition"].apply(
    lambda x: (x == "Yes").mean() * 100
)

st.bar_chart(overtime_attrition)


# Monthly Income Analysis
st.subheader("Average Monthly Income by Attrition")

income_comparison = df.groupby("Attrition")["MonthlyIncome"].mean()

st.bar_chart(income_comparison)


# Age Analysis
st.subheader("Average Age by Attrition")

age_comparison = df.groupby("Attrition")["Age"].mean()

st.bar_chart(age_comparison)

# Model Performance
st.header("Model Performance")

model_results = pd.DataFrame({
    "Model": [
        "Logistic Regression",
        "Decision Tree",
        "Balanced Random Forest"
    ],
    "Recall (Yes)": [0.34, 0.34, 0.30],
    "F1-score (Yes)": [0.44, 0.32, 0.37]
})

st.dataframe(model_results, width="stretch")
