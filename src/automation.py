import pandas as pd
import glob
import os
from datetime import datetime

def process_monthly_reports():
    print("🚀 Starting Monthly Report Automation...")

    # 1. Define paths
    # We use '..' to go up one folder, then into 'data'
    # This works because we will run the script FROM the 'src' folder
    path_to_files = '../data/*.csv' 
    csv_files = glob.glob(path_to_files)

    # Safety Check: Did we find files?
    if not csv_files:
        print("❌ No CSV files found in /data folder!")
        print("   -> Tip: Did you run generate_data.py first?")
        return

    print(f"📂 Found {len(csv_files)} files: {[os.path.basename(f) for f in csv_files]}")

    # 2. Read and Merge Files
    all_data = []
    for filename in csv_files:
        df = pd.read_csv(filename)
        # Add a column so we know which file the row came from
        df['Source_File'] = os.path.basename(filename)
        all_data.append(df)

    # Combine into one Master DataFrame
    master_df = pd.concat(all_data, ignore_index=True)
    print(f"✅ Successfully merged {len(master_df)} total rows.")

    # 3. Perform Analysis (The "Business Logic")
    
    # KPI 1: Total Revenue by Region
    region_summary = master_df.groupby('Region')['Revenue'].sum().reset_index()
    region_summary = region_summary.sort_values(by='Revenue', ascending=False)

    # KPI 2: Total Revenue by Product
    product_summary = master_df.groupby('Product')['Revenue'].sum().reset_index()
    product_summary = product_summary.sort_values(by='Revenue', ascending=False)

    # KPI 3: Monthly Trends
    # Convert 'Date' column to real datetime objects first
    master_df['Date'] = pd.to_datetime(master_df['Date'])
    master_df['Month'] = master_df['Date'].dt.strftime('%B') # Full month name
    
    # 4. Export to Excel (Professional Formatting)
    # We define the output name with today's date
    output_filename = f"Executive_Summary_{datetime.now().strftime('%Y%m%d')}.xlsx"
    output_file = f"../output/{output_filename}"
    
    # We use 'xlsxwriter' engine to create the Excel file
    try:
        with pd.ExcelWriter(output_file, engine='xlsxwriter') as writer:
            # Sheet 1: Summary Tables
            region_summary.to_excel(writer, sheet_name='Summary', startrow=1, startcol=1, index=False)
            product_summary.to_excel(writer, sheet_name='Summary', startrow=1, startcol=5, index=False)
            
            # Sheet 2: Raw Data (For auditing)
            master_df.to_excel(writer, sheet_name='Raw_Data', index=False)
            
            print(f"💾 Report successfully saved to: output/{output_filename}")
    except Exception as e:
        print(f"❌ Error saving Excel file: {e}")

if __name__ == "__main__":
    process_monthly_reports()