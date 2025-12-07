import pandas as pd
import random
from datetime import datetime, timedelta

# Configuration
months = ['Jan', 'Feb', 'Mar']
regions = ['North', 'South', 'East', 'West']
products = ['Widget A', 'Widget B', 'Widget C', 'Service Plan']

def generate_sales_data(month_name, num_rows=100):
    data = []
    for _ in range(num_rows):
        # Create random date within the month (simplified for 2024)
        day = random.randint(1, 28)
        date_str = f"2025-{month_name}-{day}"
        
        row = {
            'Date': pd.to_datetime(date_str, format='%Y-%b-%d'),
            'Region': random.choice(regions),
            'Product': random.choice(products),
            'Quantity': random.randint(1, 50),
            'Unit_Price': random.choice([10.0, 25.50, 50.0, 100.0]),
        }
        # Calculate revenue
        row['Revenue'] = row['Quantity'] * row['Unit_Price']
        data.append(row)
    
    return pd.DataFrame(data)

# Generate and Save Files
for month in months:
    df = generate_sales_data(month)
    # Save to the 'data' folder one level up
    file_path = f"../data/{month}_Sales.csv"
    df.to_csv(file_path, index=False)
    print(f"✅ Generated {file_path} with {len(df)} rows.")