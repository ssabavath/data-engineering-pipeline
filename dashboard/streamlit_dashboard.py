import streamlit as st
import pandas as pd
import mysql.connector
import plotly.express as px


# Database connection config
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Sandeep@2724",
    "database": "sales_dw"
}


# Connect to MySQL
conn = mysql.connector.connect(**DB_CONFIG)

query = "SELECT * FROM sales"

df = pd.read_sql(query, conn)


st.title("📊 Sales Data Warehouse Dashboard")

# KPI metrics
total_sales = df["sales"].sum()
total_profit = df["profit"].sum()
total_orders = df["order_id"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", round(total_sales,2))
col2.metric("Total Profit", round(total_profit,2))
col3.metric("Total Orders", total_orders)

st.divider()

# Sales by region
sales_region = df.groupby("region")["sales"].sum().reset_index()

fig = px.bar(
    sales_region,
    x="region",
    y="sales",
    title="Sales by Region"
)

st.plotly_chart(fig, use_container_width=True)


# Profit by region
profit_region = df.groupby("region")["profit"].sum().reset_index()

fig2 = px.pie(
    profit_region,
    names="region",
    values="profit",
    title="Profit Distribution by Region"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Raw Data")
st.dataframe(df)