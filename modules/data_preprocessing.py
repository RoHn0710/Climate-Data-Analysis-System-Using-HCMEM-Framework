import pandas as pd
import os

def load_data(file_path="data/climate.csv"):
    """
    Loads preprocessed climate data and ensures Week column is sequential.
    """
    if not os.path.exists(file_path):
        print("❌ Processed data file not found!")
        return None

    df = pd.read_csv(file_path)

    # Ensure week numbers are sequential (if not, reassign)
    df = df.sort_values("Week").reset_index(drop=True)
    if not df["Week"].is_monotonic_increasing or df["Week"].max() > len(df) + 2:
        df["Week"] = range(1, len(df) + 1)

    print("\n📂 Climate Data Loaded Successfully!")
    print(df.head())

    return df
