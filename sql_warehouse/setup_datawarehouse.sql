-- =====================================
-- DATA ENGINEERING PROJECT SQL SETUP
-- MySQL Data Warehouse
-- =====================================

-- 1. Create Database
CREATE DATABASE IF NOT EXISTS sales_dw;

USE sales_dw;


-- =====================================
-- 2. Create Customers Table
-- =====================================

CREATE TABLE IF NOT EXISTS customers (
customer_id VARCHAR(50),
age INT,
gender VARCHAR(20),
location VARCHAR(100),
purchase_frequency VARCHAR(50)
);


-- =====================================
-- 3. Create Sales Table
-- =====================================

CREATE TABLE IF NOT EXISTS sales (
order_id VARCHAR(50),
customer_id VARCHAR(50),
product_id VARCHAR(50),
sales FLOAT,
quantity INT,
profit FLOAT,
region VARCHAR(100)
);


-- =====================================
-- 4. Create Final View for Dashboard
-- =====================================

CREATE VIEW final_sales AS
SELECT
s.order_id,
s.customer_id,
s.product_id,
s.sales,
s.quantity,
s.profit,
s.region,
c.age,
c.gender,
c.location,
c.purchase_frequency
FROM sales s
LEFT JOIN customers c
ON s.customer_id = c.customer_id;


-- =====================================
-- 5. Business Analysis Queries
-- =====================================

-- Total Sales
SELECT SUM(sales) AS total_sales
FROM sales;


-- Sales by Region
SELECT region, SUM(sales) AS total_sales
FROM sales
GROUP BY region;


-- Profit by Region
SELECT region, SUM(profit) AS total_profit
FROM sales
GROUP BY region;


-- Quantity Sold by Region
SELECT region, SUM(quantity) AS total_quantity
FROM sales
GROUP BY region;


-- Profit by Gender
SELECT gender, SUM(profit) AS total_profit
FROM final_sales
GROUP BY gender;


-- Average Sales by Customer Location
SELECT location, AVG(sales) AS avg_sales
FROM final_sales
GROUP BY location;


-- Top 10 Most Profitable Orders
SELECT order_id, SUM(profit) AS total_profit
FROM sales
GROUP BY order_id
ORDER BY total_profit DESC
LIMIT 10;


-- Customer Spending Analysis
SELECT customer_id, SUM(sales) AS total_spent
FROM sales
GROUP BY customer_id
ORDER BY total_spent DESC;


-- =====================================
-- 6. Test Data Insert (for demonstration)
-- =====================================

INSERT INTO sales VALUES
('ORD999','C999','P999',500,2,120,'Europe');


-- Check final dataset
SELECT * FROM final_sales LIMIT 20;

INSERT INTO sales
(order_id, customer_id, product_id, sales, quantity, profit, region)
VALUES
('order1','C999','P999',800,3,200,'Europe');