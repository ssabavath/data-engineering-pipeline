## Project Overview

This project demonstrates a complete **data engineering pipeline** that collects data from multiple sources, processes it using Python, stores it in a **MySQL data warehouse**, and finally displays the results in an **interactive dashboard using Streamlit**.

The goal of this project is to simulate how real-world data systems work. In many companies, data comes from different sources, needs to be cleaned and transformed, and is then stored in a centralized database where it can be analyzed and visualized.

In this project, whenever new data is added to the database, the dashboard automatically reflects the changes.

---

# Project Architecture

The overall workflow of the system is shown below:

Data Sources (CSV Files)
↓
ETL Pipeline (Python + Pandas)
↓
MySQL Data Warehouse
↓
SQL Queries
↓
Streamlit Dashboard

This architecture represents a simplified version of a real-world data engineering system.

---

# Project Objectives

The main objectives of this project are:

• Build a complete **end-to-end data pipeline**
• Combine data from **two different datasets**
• Process and clean the data using Python
• Store the processed data in a **SQL data warehouse**
• Perform simple business analysis
• Display the results in an **interactive dashboard**

---

# Data Sources

This project uses two datasets.

## 1. Global Superstore Dataset

This dataset contains information about sales transactions.

Some of the important columns include:

* Order ID
* Customer ID
* Product ID
* Sales
* Quantity
* Profit
* Region

File location:

```
data_sources/Global_Superstore2.csv
```

---

## 2. Customer Shopping Trends Dataset

This dataset contains customer-related information.

Important columns include:

* Customer ID
* Age
* Gender
* Location
* Frequency of Purchases

File location:

```
data_sources/shopping_trends.csv
```

Both datasets are combined using the **Customer ID** column.

---

# ETL Pipeline

The project follows the **ETL process**, which stands for:

Extract → Transform → Load

---

## 1. Extract

In this step, the pipeline reads the raw datasets from CSV files.

File used:

```
etl_pipeline/extract.py
```

This script:

• Locates the dataset files
• Reads them using the Pandas library
• Loads them into DataFrames

The output of this step is:

```
sales_df
customers_df
```

---

## 2. Transform

The transformation step prepares the data for analysis.

File used:

```
etl_pipeline/transform.py
```

In this step the pipeline:

• Cleans the data
• Ensures the **Customer ID** columns have the same data type
• Merges the two datasets using Pandas

The result is a new dataset called:

```
merged_df
```

---

## 3. Load

The final step loads the processed data into the MySQL database.

File used:

```
etl_pipeline/load_to_mysql.py
```

This script:

• Connects to the MySQL database
• Inserts records into the **sales table**
• Commits the data

Database used:

```
sales_dw
```

Table used:

```
sales
```

---

# Running the ETL Pipeline

To run the entire pipeline, use the following command from the project root folder:

```
python -m etl_pipeline.run_pipeline
```

If the pipeline runs successfully, the terminal will show:

```
Starting pipeline...
Data extracted
Data transformed
Data loaded into MySQL
```

---

# Data Warehouse

The project uses **MySQL as a data warehouse** to store processed data.

Database name:

```
sales_dw
```

Main table:

```
sales
```

Table structure:

| Column      | Description                      |
| ----------- | -------------------------------- |
| order_id    | Unique identifier for each order |
| customer_id | Customer identifier              |
| product_id  | Product identifier               |
| sales       | Total sales value                |
| quantity    | Quantity sold                    |
| profit      | Profit generated                 |
| region      | Region where the sale occurred   |

---

# Business Metrics

The dashboard calculates several useful business metrics, including:

• Total Sales
• Total Profit
• Total Number of Orders
• Sales by Region
• Profit Distribution

These metrics help understand how the business is performing across different regions.

---

# Streamlit Dashboard

The visualization layer of this project is built using **Streamlit** and **Plotly**.

File location:

```
dashboard/streamlit_dashboard.py
```

The dashboard includes:

### Key Performance Indicators (KPIs)

* Total Sales
* Total Profit
* Total Orders

### Visualizations

* Sales by Region (Bar Chart)
* Profit Distribution by Region (Pie Chart)

### Data Table

The dashboard also displays the raw data stored in the database.

---

# Running the Dashboard

To start the dashboard, run:

```
streamlit run dashboard/streamlit_dashboard.py
```

Then open the following link in your browser:

```
http://localhost:8501
```

---

# Demonstrating Data Updates

One of the key features of this project is that the dashboard reflects updates when new data is added.

For example, new data can be inserted into the database using:

```
INSERT INTO sales
(order_id, customer_id, product_id, sales, quantity, profit, region)
VALUES
('ORD1001','C1001','P1001',950,4,210,'Asia');
```

After refreshing the dashboard page, the new values will appear in the charts and metrics.

---

# Project Folder Structure

```
data engineering
│
├── config
│   └── db_config.py
│
├── data_sources
│   ├── Global_Superstore2.csv
│   └── shopping_trends.csv
│
├── etl_pipeline
│   ├── extract.py
│   ├── transform.py
│   ├── load_to_mysql.py
│   └── run_pipeline.py
│
├── dashboard
│   └── streamlit_dashboard.py
│
├── test_db.py
└── README.md
```

---

# Technologies Used

The main tools and technologies used in this project are:

Python
Pandas
MySQL
Streamlit
Plotly

---

# Conclusion

This project demonstrates how a complete **data engineering pipeline** can be built using Python and SQL.

The system extracts data from multiple sources, transforms it into a usable format, stores it in a data warehouse, and displays insights through a dashboard.

Such pipelines are commonly used in real-world organizations to support data-driven decision making.
