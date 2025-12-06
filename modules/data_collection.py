import pandas as pd
import os

def collect_data(raw_file="data/raw_data.csv", update_type="weekly"):
    """
    Reads raw climate data (raw_data.csv), filters required fields,
    and prepares it for preprocessing.
    update_type: "weekly" or "monthly"
    """

    print("\n🌦️ Collecting Climate Data...")

    if not os.path.exists(raw_file):
        print("❌ Raw data file not found! Please check your dataset path.")
        return None

    # Read raw data
    df_raw = pd.read_csv(raw_file)

    # ✅ Required columns (no Humidity, added Pressure & Wind_Speed)
    required_columns = ["Date", "Temperature", "Rainfall", "Pressure", "Wind_Speed"]
    missing_cols = [col for col in required_columns if col not in df_raw.columns]
    if missing_cols:
        print(f"⚠️ Missing columns in raw data: {missing_cols}")
        return None

    df = df_raw[required_columns].dropna()

    # Convert Date column to datetime
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"]).sort_values("Date").reset_index(drop=True)

    if update_type == "weekly":
        # ✅ Sequential week numbers (1, 2, 3, ...)
        df["Week"] = ((df["Date"] - df["Date"].min()).dt.days // 7) + 1
        df["Year"] = df["Date"].dt.year

        # Compute weekly averages
        df_grouped = df.groupby("Week", as_index=False).mean(numeric_only=True)

    else:
        # Monthly grouping if needed
        df["Month"] = df["Date"].dt.month
        df["Year"] = df["Date"].dt.year
        df_grouped = df.groupby(["Year", "Month"], as_index=False).mean(numeric_only=True)

    # 🔹 Round numeric values to 2 decimals
    df_grouped = df_grouped.round(2)

    # (Optional) keep only last 20 weeks if you want a shorter dataset
    # df_grouped = df_grouped.tail(20)

    # Save cleaned dataset
    os.makedirs("data", exist_ok=True)
    df_grouped.to_csv("data/climate.csv", index=False, lineterminator="\n")

    print(f"✅ Data successfully collected and saved as 'data/climate.csv' ({update_type} average).")
    print(f"📊 Total Records Generated: {len(df_grouped)}")

    return df_grouped
