import psycopg2
from faker import Faker
import random
from datetime import datetime
from tqdm import tqdm  # progress bar

# Database connection details (match your container setup!)
DB_CONFIG = {
    "host": "localhost",
    "port": "5432",
    "dbname": "mydb",      # <- replace with your POSTGRES_DB
    "user": "myuser",      # <- replace with your POSTGRES_USER
    "password": "mypassword"  # <- replace with your POSTGRES_PASSWORD
}

# Connect to Postgres
conn = psycopg2.connect(**DB_CONFIG)
cursor = conn.cursor()

fake = Faker()

# Number of rows to generate
ROWS = 1_000_000

# Insert in batches (faster than row-by-row)
BATCH_SIZE = 5000
data_batch = []

print(f"🚀 Inserting {ROWS:,} fake rows into sales table...")

for i in tqdm(range(ROWS)):
    customer_name = fake.name()
    product_name = fake.word().capitalize()
    quantity = random.randint(1, 20)
    price = round(random.uniform(10, 500), 2)
    sale_date = fake.date_time_between(start_date="-2y", end_date="now")

    data_batch.append((customer_name, product_name, quantity, price, sale_date))

    # Insert in batches
    if len(data_batch) >= BATCH_SIZE:
        args_str = ",".join(cursor.mogrify("(%s,%s,%s,%s,%s)", row).decode("utf-8") for row in data_batch)
        cursor.execute("INSERT INTO sales (customer_name, product_name, quantity, price, sale_date) VALUES " + args_str)
        conn.commit()
        data_batch = []

# Insert leftover rows
if data_batch:
    args_str = ",".join(cursor.mogrify("(%s,%s,%s,%s,%s)", row).decode("utf-8") for row in data_batch)
    cursor.execute("INSERT INTO sales (customer_name, product_name, quantity, price, sale_date) VALUES " + args_str)
    conn.commit()

cursor.close()
conn.close()
print("✅ Done! Inserted all rows.")
