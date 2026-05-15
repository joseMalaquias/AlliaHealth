import pandas as pd
import numpy as np
from faker import Faker
import random

# Reproducibility
random.seed(42)
np.random.seed(42)

fake = Faker()

# -------------------
# 1. CUSTOMERS - Create the customers Data
# -------------------
customers = []

for i in range(1, 101):
    customers.append({
        "customer_id": i,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "email": fake.email(),
        "created_at": fake.date_between(start_date='-2y', end_date='today'),
        "country": random.choice(["Portugal", "Spain", "France", "Germany"])
    })

customers_df = pd.DataFrame(customers)

# Add duplicate
customers_df = pd.concat([customers_df, customers_df.iloc[[0]]], ignore_index=True)

# -------------------
# 2. ORDERS - Create the Orders Data
# -------------------
orders = []

for i in range(1, 301):
    customer_id = random.randint(1, 120)  # includes invalid IDs (data issue)

    amount = round(random.uniform(10, 200), 2)

    # introduce negative/zero values
    if random.random() < 0.05:
        amount = random.choice([0, -20])

    orders.append({
        "order_id": i,
        "customer_id": customer_id,
        "order_date": fake.date_between(start_date='-1y', end_date='today'),
        "product_name": random.choice(["Protein Shake", "Yoga Mat", "Vitamins"]),
        "amount": amount,
        "status": random.choice(["completed", "cancelled", "refunded"])
    })

orders_df = pd.DataFrame(orders)

# Add duplicate
orders_df = pd.concat([orders_df, orders_df.iloc[[5]]], ignore_index=True)

# -------------------
# 3. Create the Subscriptions data
# -------------------
subscriptions = []

for i in range(1, 120):
    start_date = fake.date_between(start_date='-2y', end_date='-1y')
    end_date = fake.date_between(start_date=start_date, end_date='today')

    # introduce inconsistent dates
    if random.random() < 0.05:
        end_date = start_date - pd.Timedelta(days=10)

    subscriptions.append({
        "subscription_id": i,
        "customer_id": random.randint(1, 120),
        "start_date": start_date,
        "end_date": end_date if random.random() > 0.3 else None,
        "monthly_price": round(random.uniform(20, 100), 2),
        "status": random.choice(["active", "cancelled", "expired"])
    })

subscriptions_df = pd.DataFrame(subscriptions)

# -------------------
# EXPORT
# -------------------
customers_df.to_csv("customers.csv", index=False)
orders_df.to_csv("orders.csv", index=False)
subscriptions_df.to_csv("subscriptions.csv", index=False)

print("Data generated ✅")