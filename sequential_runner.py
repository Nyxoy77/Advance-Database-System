# sequential_runner.py
import time
import pandas as pd
import psycopg2

# Database connection settings
DB_CONFIG = {
    "host": "localhost",       # since Docker maps 5432 -> 5432
    "port": "5432",
    "dbname": "mydb",          # your database name
    "user": "myuser",          # the user you created
    "password": "mypassword"   # the password you set
}

def run_query(query: str):
    try:
        # Start timer
        start = time.time()

        # Connect to database
        conn = psycopg2.connect(**DB_CONFIG)

        # Run query with pandas
        df = pd.read_sql_query(query, conn)

        # Stop timer
        end = time.time()

        conn.close()

        # Print results + time taken
        print("✅ Query Results:")
        print(df.head(10))  # Show only first 10 rows for readability
        print("\n⏱ Time taken:", round(end - start, 4), "seconds")

    except Exception as e:
        print("❌ Error:", e)


if __name__ == "__main__":
    # Example query (you can replace with CLI args later)
    query = """SELECT customer_name, total_spent, avg_order_value, rank_in_customers
FROM (
    -- Aggregate per customer
    SELECT 
        customer_name,
        SUM(quantity * price) AS total_spent,
        AVG(quantity * price) AS avg_order_value,
        RANK() OVER (ORDER BY SUM(quantity * price) DESC) AS rank_in_customers
    FROM sales
    GROUP BY customer_name
) customer_stats
WHERE customer_name IN (
    -- Pick only top 100 customers by number of orders
    SELECT customer_name
    FROM sales
    GROUP BY customer_name
    ORDER BY COUNT(*) DESC
    LIMIT 100
)
ORDER BY total_spent DESC
LIMIT 20;

"""

    run_query(query)
