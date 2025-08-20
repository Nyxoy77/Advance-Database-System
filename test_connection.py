# test_connection.py
import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        port="5432",
        dbname="mydb",       
        user="myuser",       
        password="mypassword"  
    )
    print("✅ Connection successful!")
    conn.close()
except Exception as e:
    print(f"❌ Connection failed: {e}")
