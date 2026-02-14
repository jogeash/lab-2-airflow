import pandas as pd
import os

def extract_data(**context):
    print("=== EXTRACT STARTED ===")
    
    input_file = '/opt/airflow/fashion_data/raw_fashion_sales.csv'
    output_file = '/opt/airflow/fashion_data/extracted_fashion_sales.csv'
    
    # Read CSV
    df = pd.read_csv(input_file)
    print(f"Extracted {len(df)} records")
    
    # Save
    df.to_csv(output_file, index=False)
    print(f"Saved to {output_file}")
    
    print("=== EXTRACT COMPLETED ===")
    return output_file