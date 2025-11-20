import psycopg
import os

DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_PORT = os.getenv("DB_PORT")

# Construct the connection string
CONN_STRING =f"host={DB_HOST} dbname={DB_NAME} user={DB_USER} password={DB_PASS} port={DB_PORT}"

def test_connection():
    """Function to test the database connection and fetch employees."""
    try:
        # Connect to your PostgreSQL database
        with psycopg.connect(CONN_STRING) as conn:
            print("✅ Connection to PostgreSQL successful!")
            # Open a cursor to perform database operations
            with conn.cursor() as cur:
                # Execute a query
                cur.execute("SELECT name, role, hourly_cost FROM Employees LIMIT 5;")
                # Fetch all the records
                records = cur.fetchall()
                print("Fetched 5 employees from the database:")
                for rec in records:
                    print(rec)
    except Exception as e:
        print(f"❌ Error connecting to database: {e}")

if __name__ == "__main__":
    test_connection()