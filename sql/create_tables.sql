CREATE DATABASE IF NOT EXISTS fashion_db;

USE fashion_db;

CREATE TABLE IF NOT EXISTS fashion_sales (
    order_id VARCHAR(50) PRIMARY KEY,
    customer_id VARCHAR(50),
    product_name VARCHAR(200),
    category VARCHAR(100),
    size VARCHAR(20),
    color VARCHAR(50),
    quantity INTEGER,
    unit_price DECIMAL(10, 2),
    total_amount DECIMAL(10, 2),
    discount_amount DECIMAL(10, 2),
    final_amount DECIMAL(10, 2),
    order_date DATE,
    order_year INTEGER,
    order_month INTEGER,
    order_day INTEGER,
    day_of_week VARCHAR(20)
);

CREATE INDEX idx_customer ON fashion_sales(customer_id);
CREATE INDEX idx_category ON fashion_sales(category);
CREATE INDEX idx_date ON fashion_sales(order_date);