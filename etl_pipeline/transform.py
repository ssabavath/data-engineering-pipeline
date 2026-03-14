import pandas as pd

def transform_data(sales_df, customers_df):

    # convert Customer ID columns to string
    sales_df["Customer ID"] = sales_df["Customer ID"].astype(str)
    customers_df["Customer ID"] = customers_df["Customer ID"].astype(str)

    # merge datasets
    merged_df = pd.merge(
        sales_df,
        customers_df,
        on="Customer ID",
        how="left"
    )

    return merged_df