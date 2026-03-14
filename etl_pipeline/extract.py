import pandas as pd
import os

def extract_data():

    base_path = os.path.dirname(os.path.dirname(__file__))

    sales_path = os.path.join(base_path, "data_sources", "Global_Superstore2.csv")
    customer_path = os.path.join(base_path, "data_sources", "shopping_trends.csv")

    sales_df = pd.read_csv(sales_path, encoding="latin1")
    customers_df = pd.read_csv(customer_path, encoding="latin1")

    return sales_df, customers_df