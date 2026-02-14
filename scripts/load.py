import pandas as pd
import psycopg2
from psycopg2.extras import execute_values
import os

def load_data(**context):
    print("=== LOAD STARTED ===")
    
    input_file = '/opt/airflow/fashion_data/transformed_fashion_sales.csv'
    
    try:
        # Read transformed data
        df = pd.read_csv(input_file)
        print(f"Loading {len(df)} records")
        
        # Database connection with error handling
        print("Connecting to PostgreSQL...")
        conn = psycopg2.connect(
            host=os.getenv('POSTGRES_HOST', 'postgres'),
            database='airflow',  # Connect to airflow DB first
            user=os.getenv('POSTGRES_USER', 'airflow'),
            password=os.getenv('POSTGRES_PASSWORD', 'airflow'),
            port=os.getenv('POSTGRES_PORT', '5432')
        )
        conn.autocommit = True
        cursor = conn.cursor()
        
        # Create fashion_db database if it doesn't exist
        print("Creating fashion_db database...")
        cursor.execute("SELECT 1 FROM pg_database WHERE datname = 'fashion_db'")
        exists = cursor.fetchone()
        if not exists:
            cursor.execute('CREATE DATABASE fashion_db')
            print("Database fashion_db created")
        else:
            print("Database fashion_db already exists")
        
        cursor.close()
        conn.close()
        
        # Reconnect to fashion_db
        print("Connecting to fashion_db...")
        conn = psycopg2.connect(
            host=os.getenv('POSTGRES_HOST', 'postgres'),
            database='fashion_db',
            user=os.getenv('POSTGRES_USER', 'airflow'),
            password=os.getenv('POSTGRES_PASSWORD', 'airflow'),
            port=os.getenv('POSTGRES_PORT', '5432')
        )
        cursor = conn.cursor()
        
        # Create table
        print("Creating table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS fashion_sales (
                order_id VARCHAR(50) PRIMARY KEY,
                customer_id VARCHAR(50),
                product_name VARCHAR(200),
                category VARCHAR(100),
                size VARCHAR(20),
                color VARCHAR(50),
                quantity INTEGER,
                unit_price DECIMAL(10, 2),
                total_amount DECIMAL(10, 2),
                discount_amount DECIMAL(10, 2),
                final_amount DECIMAL(10, 2),
                order_date DATE,
                order_year INTEGER,
                order_month INTEGER,
                order_day INTEGER,
                day_of_week VARCHAR(20)
            );
        """)
        conn.commit()
        print("Table created/verified")
        
        # Prepare data - handle any missing columns
        required_columns = ['order_id', 'customer_id', 'product_name', 'category', 'size', 
                           'color', 'quantity', 'unit_price', 'total_amount', 'discount_amount',
                           'final_amount', 'order_date', 'order_year', 'order_month', 
                           'order_day', 'day_of_week']
        
        # Check if all columns exist
        missing_cols = set(required_columns) - set(df.columns)
        if missing_cols:
            print(f"Warning: Missing columns: {missing_cols}")
            print(f"Available columns: {list(df.columns)}")
        
        # Select only available columns
        available_cols = [col for col in required_columns if col in df.columns]
        records = df[available_cols].values.tolist()
        
        # Insert data with proper column list
        print(f"Inserting {len(records)} records...")
        placeholders = ','.join(['%s'] * len(available_cols))
        columns_str = ','.join(available_cols)
        
        insert_query = f"""
            INSERT INTO fashion_sales ({columns_str}) 
            VALUES %s
            ON CONFLICT (order_id) DO UPDATE SET
                total_amount = EXCLUDED.total_amount,
                final_amount = EXCLUDED.final_amount
        """
        
        execute_values(cursor, insert_query, records)
        conn.commit()
        
        print(f"✓ Loaded {len(records)} records")
        
        # Verify
        cursor.execute("SELECT COUNT(*) FROM fashion_sales")
        count = cursor.fetchone()[0]
        print(f"✓ Total records in database: {count}")
        
        # Show sample data
        cursor.execute("SELECT category, COUNT(*) FROM fashion_sales GROUP BY category")
        print("\nCategory breakdown:")
        for row in cursor.fetchall():
            print(f"  {row[0]}: {row[1]} records")
        
        cursor.close()
        conn.close()
        
        print("=== LOAD COMPLETED SUCCESSFULLY ===")
        return True
        
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        raise e