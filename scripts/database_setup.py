import pandas as pd
import sqlite3
import os
import numpy as np

# --- 1. Define File Paths ---
# Path to your raw Kaggle CSV
raw_csv_path = './data/00_raw/raw_funnel_data.csv' # Or whatever you named your customer_journey.csv

# Path for your new SQL database
db_folder = './data/database/'
db_path = os.path.join(db_folder, 'company_data.db')

# Create the folder if it doesn't exist
os.makedirs(db_folder, exist_ok=True)


# --- 2. Load and Enhance the Data ---
try:
    df = pd.read_csv(raw_csv_path)
except FileNotFoundError:
    print(f"Error: Make sure your raw data file is at: {raw_csv_path}")
    # Handle error appropriately

# --- Feature Engineering: Create a 'Revenue' column ---
# We'll assign a random revenue between $50 and $300 for every row where a purchase was made
purchase_mask = (df['Purchased'] == 1)
num_purchases = purchase_mask.sum()
df.loc[purchase_mask, 'Revenue'] = np.random.randint(50, 301, size=num_purchases)
df['Revenue'].fillna(0, inplace=True) # Fill non-purchases with 0 revenue

# Rename 'ReferralSource' to 'Channel' for clarity in this project
df.rename(columns={'ReferralSource': 'Channel'}, inplace=True)

# Select relevant columns for our "internal database"
internal_data = df[['SessionID', 'UserID', 'Timestamp', 'PageType', 'DeviceType', 'Country', 'Channel', 'Purchased', 'Revenue']]


# --- 3. Save to SQLite Database ---
try:
    # Connect to the database (this will create the file)
    conn = sqlite3.connect(db_path)

    # Write the DataFrame to a SQL table named 'web_traffic'
    # 'if_exists='replace'' is good for testing, so you can re-run this script
    internal_data.to_sql('web_traffic', conn, if_exists='replace', index=False)

    conn.close()
    
    print(f"Success! Your 'company_data.db' has been created at: {db_path}")
    print(f"The database contains a table 'web_traffic' with {len(internal_data)} records.")

except Exception as e:
    print(f"An error occurred: {e}")