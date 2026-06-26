import csv
from datetime import datetime

# 1. Raw Data Extraction Layer (Simulated Platform Input)
def extract_workspace_data():
    """Simulates pulling daily earnings logs from digital workspaces."""
    print("[INFO] Extracting raw logs from workspace pipeline...")
    raw_logs = [
        {"date": "2026-06-23", "platform": "Primary", "amount_usd": 7.35},
        {"date": "2026-06-24", "platform": "Primary", "amount_usd": 7.35},
        {"date": "2026-06-25", "platform": "Primary", "amount_usd": 7.35},
        {"date": "2026-06-26", "platform": "Secondary", "amount_usd": 45.00},
    ]
    return raw_logs

# 2. Transformation Engine (Data Cleaning & Currency Conversion)
def transform_data(raw_data, exchange_rate_cad=1.42):
    """Cleans data, validates values, and converts USD directly to CAD."""
    print(f"[INFO] Transforming data using live CAD/USD multiplier: {exchange_rate_cad}")
    processed_records = []
    
    for record in raw_data:
        try:
            # Validate and parse date format safely
            clean_date = datetime.strptime(record["date"], "%Y-%m-%d").date()
            usd_amount = float(record["amount_usd"])
            
            # Calculate currency transformation
            cad_amount = round(usd_amount * exchange_rate_cad, 2)
            
            # Construct optimized data schema
            transformed_record = {
                "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Activity_Date": clean_date,
                "Platform_Source": record["platform"],
                "Value_USD": usd_amount,
                "Value_CAD": cad_amount,
                "Audit_Status": "VERIFIED"
            }
            processed_records.append(transformed_record)
        except (ValueError, KeyError) as error:
            print(f"[ERROR] Skipping anomalous record due to formatting: {error}")
            
    return processed_records

# 3. Loading Layer (Automated Audit Ledger Generation)
def load_to_ledger(processed_data, file_name="workspace_audit_ledger.csv"):
    """Saves the transformed dataset into a structured CSV database."""
    if not processed_data:
        print("[WARNING] No verified records available to load.")
        return
        
    fields = ["Timestamp", "Activity_Date", "Platform_Source", "Value_USD", "Value_CAD", "Audit_Status"]
    
    try:
        with open(file_name, mode="w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(processed_data)
        print(f"[SUCCESS] Master audit database compiled successfully: {file_name}")
    except IOError as error:
        print(f"[CRITICAL] Database write operation failed: {error}")

# 4. Master Orchestration Loop
if __name__ == "__main__":
    print("--- STARTING AUTOMATED STEM PIPELINE RUN ---")
    raw_dataset = extract_workspace_data()
    cleaned_dataset = transform_data(raw_dataset)
    load_to_ledger(cleaned_dataset)
    print("--- PIPELINE EXECUTION COMPLETE ---")
