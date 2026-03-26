import pandas as pd
import random
import os
from faker import Faker
from google.cloud import bigquery
from google.cloud.exceptions import NotFound

fake = Faker()

# -------------------
# Setup
# -------------------
os.makedirs("data", exist_ok=True)

client = bigquery.Client()
print(f"Using project: {client.project}")

dataset_id = "ecommerce_dataset"
dataset_ref = client.dataset(dataset_id)

# -------------------
# Create Dataset
# -------------------
try:
    client.get_dataset(dataset_ref)
    print("Dataset already exists")
except NotFound:
    dataset = bigquery.Dataset(dataset_ref)
    dataset.location = "US"
    client.create_dataset(dataset)
    print("Dataset created")

# -------------------
# Generate Users (once)
# -------------------
users_file = "data/users.csv"

if not os.path.exists(users_file):
    users = []
    for i in range(100):
        users.append({
            "user_id": i + 1,
            "name": fake.name(),
            "location": fake.city(),
            "signup_date": fake.date_between(start_date='-2y', end_date='today')
        })

    pd.DataFrame(users).to_csv(users_file, index=False)
    print("Users data created")
else:
    print("Users data already exists")

# -------------------
# Generate Products (once)
# -------------------
products_file = "data/products.csv"

if not os.path.exists(products_file):
    categories = ["Electronics", "Clothing", "Books", "Home", "Sports"]

    products = []
    for i in range(50):
        products.append({
            "product_id": i + 1,
            "name": fake.word().capitalize(),
            "category": random.choice(categories),
            "price": round(random.uniform(10, 500), 2)
        })

    pd.DataFrame(products).to_csv(products_file, index=False)
    print("Products data created")
else:
    print("Products data already exists")

# -------------------
# Incremental Orders
# -------------------
orders_file = "data/orders.csv"

if os.path.exists(orders_file):
    existing_orders_df = pd.read_csv(orders_file)
    start_id = existing_orders_df["order_id"].max() + 1
else:
    existing_orders_df = pd.DataFrame()
    start_id = 1

new_orders = []
for i in range(50):
    new_orders.append({
        "order_id": start_id + i,
        "user_id": random.randint(1, 100),
        "product_id": random.randint(1, 50),
        "quantity": random.randint(1, 5),
        "order_date": fake.date_between(start_date='-30d', end_date='today')
    })

new_orders_df = pd.DataFrame(new_orders)
final_orders_df = pd.concat([existing_orders_df, new_orders_df], ignore_index=True)
final_orders_df.to_csv(orders_file, index=False)

print(f"Incremental orders added. Total rows: {len(final_orders_df)}")

# -------------------
# File Safety Checks
# -------------------
assert os.path.exists(users_file), "Users file missing"
assert os.path.exists(products_file), "Products file missing"
assert os.path.exists(orders_file), "Orders file missing"

# -------------------
# Upload to BigQuery
# -------------------
def upload_table(table_name, file_path):
    table_id = f"{client.project}.{dataset_id}.{table_name}"

    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
        autodetect=True,
        write_disposition="WRITE_TRUNCATE",
    )

    with open(file_path, "rb") as source_file:
        job = client.load_table_from_file(source_file, table_id, job_config=job_config)

    job.result()
    print(f"{table_name} uploaded")

upload_table("users", users_file)
upload_table("products", products_file)
upload_table("orders", orders_file)

print("All tables uploaded")

# -------------------
# SQL TRANSFORMATIONS (FULL AUTOMATION)
# -------------------

queries = [

# FACT TABLE
"""
CREATE OR REPLACE TABLE ecommerce_dataset.fact_orders AS
SELECT
    o.order_id,
    o.user_id,
    o.product_id,
    p.price,
    o.quantity,
    (p.price * o.quantity) AS total_price,
    DATE(o.order_date) AS order_date
FROM ecommerce_dataset.orders o
JOIN ecommerce_dataset.products p
ON o.product_id = p.product_id
WHERE 
    o.quantity > 0
    AND p.price IS NOT NULL
    AND o.user_id IS NOT NULL
""",

# PARTITIONED TABLE
"""
CREATE OR REPLACE TABLE ecommerce_dataset.fact_orders_partitioned
PARTITION BY order_date AS
SELECT * FROM ecommerce_dataset.fact_orders
""",

# USER METRICS
"""
CREATE OR REPLACE TABLE ecommerce_dataset.user_metrics AS
SELECT
    user_id,
    COUNT(order_id) AS total_orders,
    SUM(total_price) AS total_spent,
    AVG(total_price) AS avg_order_value
FROM ecommerce_dataset.fact_orders_partitioned
GROUP BY user_id
""",

# DAILY REVENUE
"""
CREATE OR REPLACE TABLE ecommerce_dataset.daily_revenue AS
SELECT
    order_date,
    SUM(total_price) AS total_revenue,
    COUNT(order_id) AS total_orders
FROM ecommerce_dataset.fact_orders_partitioned
GROUP BY order_date
ORDER BY order_date
""",

# TOP PRODUCTS
"""
CREATE OR REPLACE TABLE ecommerce_dataset.top_products AS
SELECT
    product_id,
    SUM(quantity) AS total_units_sold,
    SUM(total_price) AS total_revenue
FROM ecommerce_dataset.fact_orders_partitioned
GROUP BY product_id
ORDER BY total_revenue DESC
"""
]

for query in queries:
    client.query(query).result()

print("All SQL transformations completed")