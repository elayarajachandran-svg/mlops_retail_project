import pandas as pd
import os

def process_raw_data(input_path, output_path):
    """
    Loads raw data, cleans it, performs feature engineering,
    and saves the processed data.
    """
    print(f"Reading raw data from {input_path}...")
    df = pd.read_csv(input_path)

    # --- Data Cleaning ---
    # Convert invoice_date to datetime objects
    df['invoice_date'] = pd.to_datetime(df['invoice_date'], format='%d/%m/%Y')
    
    # Standardize column names (e.g., lowercase)
    df.columns = df.columns.str.lower().str.replace(' ', '_')

    # --- Feature Engineering ---
    # Calculate total price for each transaction
    df['total_price'] = df['quantity'] * df['price']
    
    # Extract year, month, and day for seasonal analysis
    df['year'] = df['invoice_date'].dt.year
    df['month'] = df['invoice_date'].dt.month
    df['day_of_week'] = df['invoice_date'].dt.day_name()
    
    # --- Save Processed Data ---
    # Ensure the output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Processed data saved to {output_path}")

if __name__ == '__main__':
    # Define file paths
    RAW_DATA_PATH = os.path.join('data', 'raw', 'customer_shopping_data.csv')
    PROCESSED_DATA_PATH = os.path.join('data', 'processed', 'cleaned_data.csv')
    
    # Run the processing function
    process_raw_data(RAW_DATA_PATH, PROCESSED_DATA_PATH)