DROP TABLE IF EXISTS sales;

CREATE TABLE sales (
    order_id INT,
    order_date DATE,
    customer VARCHAR(100),
    product VARCHAR(100),
    region VARCHAR(50),
    sales FLOAT,
    cost FLOAT,
    profit FLOAT,
    profit_margin FLOAT
);


