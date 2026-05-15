---------------------------------
-- José Malaquias - 15th May 2026
---------------------------------


-- Create Database
DROP DATABASE if exists allia;

CREATE DATABASE allia;
-- Create empty tables

DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS subscriptions;

CREATE TABLE customers(
	customer_id INT,
	first_name TEXT,
	last_name TEXT,
	email TEXT, 
	created_at DATE,
	country TEXT
);

CREATE TABLE orders(
	order_id INT,
	customer_id INT,
	order_date DATE,
	product_name TEXT,
	amount NUMERIC,
	status TEXT
);

CREATE TABLE subscriptions(
	subscriptions_id INT,
	customer_id INT,
	start_date DATE,
	end_date DATE,
	monthly_price NUMERIC,
	status TEXT
);
