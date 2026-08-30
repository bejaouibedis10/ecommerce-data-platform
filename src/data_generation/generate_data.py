from faker import Faker
import pandas as pd
import random

fake = Faker()

customers = []

for i in range(1, 1001):
    customers.append({
        "customer_id": i,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "email": fake.email(),
        "country": fake.country(),
        "city": fake.city(),
        "signup_date": fake.date_between(
            start_date="-3y",
            end_date="today"
        )
    })

df = pd.DataFrame(customers)

df.to_csv(
    "data/raw/customers.csv",
    index=False
)

print(f"Generated {len(df)} customers")