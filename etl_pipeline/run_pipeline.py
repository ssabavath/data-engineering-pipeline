from etl_pipeline.extract import extract_data
from etl_pipeline.transform import transform_data
from etl_pipeline.load_to_mysql import load_data
print("Starting pipeline...")

sales_df, customers_df = extract_data()

print("Data extracted")

merged_df = transform_data(sales_df, customers_df)

print("Data transformed")

load_data(merged_df)

print("Data loaded into MySQL")