import pandas as pd
import random
import os
from faker import Faker

fake = Faker()

os.makedirs("data", exist_ok=True)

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

    users_df = pd.DataFrame(users)
    users_df.to_csv(users_file, index=False)
    print("Users data created")
else:
    print("Users data already exists")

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

    products_df = pd.DataFrame(products)
    products_df.to_csv(products_file, index=False)
    print("Products data created")
else:
    print("Products data already exists")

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

print("Incremental orders data added")