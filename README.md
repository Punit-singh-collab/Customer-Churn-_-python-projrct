# Customer-Churn-_-python-projrct
Customer-Churn-_-python-projrct
# Customer Churn Analysis & Prediction

🚀 **Live Streamlit App:** [Launch Customer Churn App](https://customer-churn--python-projrct-jmnih9u39ecwp23a2mmnqc.streamlit.app/)

## Project Overview
This project explores a telecom **Customer Churn** dataset (`Customer Churn (1).csv`) containing **7,043 customer records** and **21 features** covering customer demographics, subscribed services, account/contract details, billing amounts, and churn status (`Churn`).

The goal of the project is to clean the data, engineer readable features, uncover key patterns behind customer churn through exploratory data analysis (EDA), and present an interactive web experience via Streamlit.

## Dataset & Data Cleaning
- **Dataset Size:** 7,043 rows and 21 columns.
- **Fixing `TotalCharges`:** `TotalCharges` initially loaded as an `object` (text) column due to blank space strings (`" "`)—typically for brand-new customers (`tenure = 0`) who have not completed a full billing cycle. Replacing `" "` with `"0"` and converting to a numeric `float` resolves missing values and enables numerical analysis.
- **Data Quality Checks:** Verified `0` duplicate rows and `0` null values after cleaning `TotalCharges`.

## Feature Engineering
- **Senior Citizen Labels:** Mapped the numeric `SeniorCitizen` indicator (`0` / `1`) into readable labels (`"No"` / `"Yes"`) in a `SeniorCitizenType` column for clearer tables and charts.

## Key Exploratory Data Analysis (EDA) Findings
- **Overall Churn Rate:** Roughly **73.5%** of customers stay (`Churn = No`, 5,174) while **~26.5%** churn (`Churn = Yes`, 1,869), showing a moderate class imbalance.
- **Senior Citizens:** Senior citizens churn at a noticeably higher rate (**~41.68%**) compared to non-senior citizens (**~23.61%**).
- **Tenure & Charges:** Churn is heavily concentrated among newer customers with shorter `tenure` and lower cumulative `TotalCharges`, tapering off as tenure grows longer.
- **Contract Type:** Month-to-month customers show substantially higher churn than customers locked into one-year or two-year contracts.

## Live Demo & Repository Files
- **Streamlit App:** https://customer-churn--python-projrct-jmnih9u39ecwp23a2mmnqc.streamlit.app/
- **Notebook:** `customer_churn_python_project.ipynb`
- **Dependencies:** `requirements.txt`
