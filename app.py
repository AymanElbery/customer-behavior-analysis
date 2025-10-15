import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Customer Behavior Analysis",
    page_icon=":bar_chart:",
    layout="wide",
)

@st.cache_data
def load_data():
    # Simulate loading data
    data = pd.read_csv('data/customer_behavior.csv', delimiter=';')
    return data

def data_quality_section(data):
    st.subheader("1. Data Quality & Structure:")

    # - Rename columns to remove spaces and convert to lowercase
    st.write("- Rename columns to remove spaces and convert to lowercase:")
    data.columns = data.columns.str.strip().str.lower().str.replace(' ', '_')
    st.write(data.columns)

    # - Process Object columns to float format (avg_order_value, discount_rate_per_visited_products)
    st.write("- Process Object columns to float format:")
    st.write("(avg_order_value - discount_rate_per_visited_products - product_detail_view_per_app_session - add_to_cart_per_session)")
    data['avg_order_value'] = data['avg_order_value'].str.replace(',', '.').astype(float)
    data['discount_rate_per_visited_products'] = data['discount_rate_per_visited_products'].str.replace(',', '.').astype(float)
    data['product_detail_view_per_app_session'] = data['product_detail_view_per_app_session'].str.replace(',', '.').astype(float)
    data['add_to_cart_per_session'] = data['add_to_cart_per_session'].str.replace(',', '.').astype(float)

def data_analysis_section(data):
    st.subheader("2. Data Analysis:")
    # - Distribution of numerical variables
    st.write("- Distribution of numerical variables except **user_id** and **location_code**:")
    num_cols = data.select_dtypes(include=np.number).columns.tolist()
    # exclude user_id from numerical columns
    num_cols.remove('user_id')
    num_cols.remove('location_code')
    st.write(data[num_cols].describe())
    # - Distribution of non numerical variables:
    st.write("- Distribution of non numerical variables:")
    cat_cols = data.select_dtypes(include='object').columns.tolist()
    st.write(data[cat_cols].describe())

def data_visualization_section(data):
    st.subheader("3. Data Visualization:")

    # - Histogram plots for numerical variables
    numerical_cols = data.select_dtypes(include=np.number).columns
    numerical_cols = [col for col in numerical_cols if col not in ['user_id', 'location_code', 'churn']]
    fig, axes = plt.subplots(5, 3, figsize=(24, 24))
    fig.suptitle('Histograms of Numerical Variables', fontsize=20)
    for i in range(5):
        for j in range(3):
            if i * 3 + j >= len(numerical_cols):
                axes[i, j].axis('off')
                continue
            col = numerical_cols[i * 3 + j]
            sns.histplot(data[col], kde=True, ax=axes[i, j])

    st.pyplot(fig)

    st.write("---")
    # - churn count distribution
    st.write("- Churn Count Distribution:")
    st.write(data.churn.value_counts())

    fige, ax = plt.subplots(1, 2, figsize=(12, 6))
    plt.pie(data['churn'].value_counts(), labels=['Not Churn', 'Churn'], autopct='%.0f%%', colors=['lightblue', 'lightcoral'], explode=[0.05, 0.05], startangle=160)
    cp = sns.countplot(x=data['churn'], ax=ax[0], palette='husl', hue=data['churn'])
    cp.set_title('Count of Churn', fontsize=14)
    cp.set_xlabel('Churn', fontsize=12)
    cp.set_ylabel('Number of Customers', fontsize=12)

    st.pyplot(fige)

    st.write("---")
    print(data.info())
    # - bar plots for categorical variables
    st.write("- Categorical Variables Distribution:")
    data['location_code'] = data['location_code'].astype('object')
    categorical_cols = data.select_dtypes(include='object').columns
    f, a = plt.subplots(1, len(categorical_cols), figsize=(15, 3))
    for i, col in zip(categorical_cols, a):
        temp = data[i].value_counts()
        sns.barplot(x=temp.index, y=temp.values, ax=col, palette='coolwarm')
        col.set_title(f'Count of {i}', fontsize=9)
        col.set_xlabel('')

    st.pyplot(f)

def main():
    st.title("Customer Behavior Analysis Dashboard")

    # Load data
    data = load_data()
    st.write("This app analyzes customer behavior based on various attributes.")
    st.write(f"Here is a sample dataset of :red[**{len(data)}**] customers:")
    st.write(data)
    st.write("---")

    # 1. Data Quality & Structure Questions
    data_quality_section(data)
    st.write(data)
    st.write("---")

    # 2. Data Analysis Questions
    data_analysis_section(data)
    st.write("---")

    # 3. Data Visualization Questions
    data_visualization_section(data)
    st.write("---")

    

if __name__ == "__main__":
    main()