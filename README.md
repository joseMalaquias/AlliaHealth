# AlliaHealth Challenge Technical Exercise

Work done by José Malaquias

## Installation

I had to install numpy faker. It is a helpful tool to generate fake data

I did this exercise on a macbook M1. 
I installed Postgres using the IDE DBeaver



## Part 1 

### Data Assumptions
- Customers were created within last 2 years
- Orders are from this year
- Subscriptions last 0-2 years
- Countries limited to some EU countries

I introduced some data issues:
- Duplicate records
- Invalid customer_id in orders
- Negative/ zero Amount
- Nullable end_date
- Inconsistent dates

The building of the dataset can be seen in script: generate_data.py

I used the Faker library to create realistic names, emails, dates. 
I used random and numpy to generate numeric values such as order amounts and subscription prices
A fixed random seed was set to ensure you can reproduce the data. 

I created the dataset so that it had 50+ customers, it created multiple orders per custom with different statuses and values. 
It generates different subscriptions. 

It helps simulate real world scenarios. 

I exported data as CSVs files. 

## Part 2
In this part we created 4 scripts:
- 1-CreateDatabase.sql (just database creation)
- 2-CreateTables.sql
- 3-LoadData.sql
- 4-TransformData.sql

I created empty tables to host the data. I define what are the types and column sizes we want the tables to have. 
I could ingest data in many different ways, but in order to make it easier for this exercise I just executed the COPY command in SQL, defining the path of the CSVs. 

In script 3 we started with our tables populated. I created a cleaned_orders table with no duplicates to have only completed orders. I filtrated negative amounts and added order_month column. 

The customer_summary table was built with one row per customer. It includes information such as: Total orders, Total revenue, First e last dates, Active subscription flag. It also includes customers with no orders (LEFT JOIN)

The monthly metrics query shows the total revenue, unique customers, and average order value by month. 


## Part 3 - Data Modeling
I would follow meddalion architecture with 3 layers
- **bronze (raw)**: loaded as received
- **silver**: cleaned and tranformed data
- ** Gold (final)**: Data ready for reporting

I would use a star schema because it is easy to understand, it performs well for analytical queries, it is popular. 


I would have 2 fact tables:

### **fact_orders**: 
One row per order
Contains: order_id, customer_id, order_date, product_name, amount. This is the main table

### **fact_subscriptions**
One per subscription. It captures changes in activity and status

### Dim tables
And I would have the dimension table dim_customers, with the columns: customer_id, full_name, email, country, created_at.
This data is static and always never changes. 

I would also add the dim_date dimension. It is often helpful for analytical teams. It would have date month, year

### SCDs

I would use Slowly changing dimension type 2 for customer data. Because we can track changes over time. It adds or updates records. 


### Data Structure

I would have:
- bronze: customers, orders, subscriptions
- silver: stg_customers, stg_orders, cleaned_orders
- gold: fact_orders, dim_customers, customer_summary

### Dataflow
1. Create Database
2. Create empty tables
3. COPY data from CSVs to empty tables
4. Clean and validate data
5. Transform data
6. Use data for reporting


## Part 4 - Data Quality

- **1**: Check for NULLs. Sometimes it is normal for a value to be null, but in certain cases it can't happen. It can't be null if the column is used to calculate the key, it can't be null if it identifies the customer, and others... Null values in columns used for joins will break the query. 

- **2**: Ensure customer_id values are present in orders and subscriptions. And check if the latter 2 have unidentified customer_id(s). Basically prevent orphans. 
- **3**: Check for duplicates and if they exist choose the right one. See if the calculation of the key can be improved to prevent duplicates. 
- **4**: Validate if data formats are correct, Currency, values, invoices, dates, IDs all have formats that need to be precise. We need consistency. 
- **5**: See if the values make sense. Order amounts have to be positive, a start date has to be before laast date. See if the values are right even if the pipeline does not fail. Basically see if it follows business rules and language. 


## Part 5 - Engineering Practices

I would use Github. It is a very popular and reliable tool to use. It can version control all kinds of languages scripts (SQL, Python, Java, iPython), as well as save Documentation. Changes would be done via commits and pushes. It also limits who can access what. 

As a deployment option I would deploy the pipeline using an orchestrator such as Airflow. We could also have a Data factory or a scheduler running the task. Scripts would be executed in a defined order.

To monitor the process I would implement a logging mechanism that would warn me when something is not right. It would have to audit each step. It would give us timestamps and messages. 

It is important to have good documentation. If someone else needs to work on things we did, it is easier and faster if that person has good documentation. The documentation should have information such as: how to install, what kind of data, the format of data, the datatypes, column sizes, Joins to be made, how pipeline is built and how to run or fix it.  


