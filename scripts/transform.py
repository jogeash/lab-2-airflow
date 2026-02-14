import pandas as pd

def transform_data(**context):
    print("=== TRANSFORM STARTED ===")
    
    input_file = '/opt/airflow/fashion_data/extracted_fashion_sales.csv'
    output_file = '/opt/airflow/fashion_data/transformed_fashion_sales.csv'
    
    # Read data
    df = pd.read_csv(input_file)
    print(f"Initial records: {len(df)}")
    
    # Remove duplicates
    df = df.drop_duplicates(subset=['order_id'])
    
    # Handle missing values
    df['size'] = df['size'].fillna('Unknown')
    df['color'] = df['color'].fillna('Not Specified')
    
    # Convert date
    df['order_date'] = pd.to_datetime(df['order_date'])
    
    # Calculate fields
    df['total_amount'] = df['quantity'] * df['unit_price']
    df['discount_amount'] = df['total_amount'] * (df['discount_percent'] / 100)
    df['final_amount'] = df['total_amount'] - df['discount_amount']
    
    # Extract date parts
    df['order_year'] = df['order_date'].dt.year
    df['order_month'] = df['order_date'].dt.month
    df['order_day'] = df['order_date'].dt.day
    df['day_of_week'] = df['order_date'].dt.day_name()
    
    # Remove invalid data
    df = df[(df['quantity'] > 0) & (df['unit_price'] > 0)]
    
    print(f"Final records: {len(df)}")
    
    # Save
    df.to_csv(output_file, index=False)
    print(f"Saved to {output_file}")
    
    print("=== TRANSFORM COMPLETED ===")
    return output_file