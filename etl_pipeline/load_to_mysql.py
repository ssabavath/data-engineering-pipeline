import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import mysql.connector
from config.db_config import DB_CONFIG


def load_data(df):

    conn = mysql.connector.connect(**DB_CONFIG)

    cursor = conn.cursor()

    for _, row in df.iterrows():

        cursor.execute("""
        INSERT INTO sales
        (order_id, customer_id, product_id, sales, quantity, profit, region)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """,(
            row["Order ID"],
            row["Customer ID"],
            row["Product ID"],
            row["Sales"],
            row["Quantity"],
            row["Profit"],
            row["Region"]
        ))

    conn.commit()
    conn.close()