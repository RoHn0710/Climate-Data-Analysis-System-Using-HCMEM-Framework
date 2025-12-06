from modules.data_collection import collect_data
from modules.data_preprocessing import load_data
from modules.data_visualization import plot_climate_trends
from modules.regression_model import train_and_evaluate
from modules.hcmem_model import simulate_hcmem
import pandas as pd
import numpy as np

def main():
    print("\n🌍 Climate Data Analysis System (HCMEM Framework)")

    collected_df = collect_data(update_type="weekly")
    if collected_df is None:
        print("⚠️ Data collection failed. Exiting...")
        return

    df = load_data("data/climate.csv")
    plot_climate_trends(df)

    # Train regression model
    model, scaler = train_and_evaluate(df)

    if model is not None:
        # Prepare next week's input
        last_row = df.iloc[-1]
        next_week = pd.DataFrame([{
            "Week": last_row["Week"] + 1,
            "Rainfall": last_row["Rainfall"],
            "Pressure": last_row["Pressure"],
            "Wind_Speed": last_row["Wind_Speed"]
        }])

        # Scale input before prediction
        X_scaled = scaler.transform(next_week)
        pred_temp = model.predict(X_scaled)
        predicted_temp = pred_temp[0]

        print(f"\n🌡️ Predicted Temperature for Week {int(last_row['Week'] + 1)}: {predicted_temp:.2f} °C")

        # --- HCMEM Simulation ---
        hcmem_temp = simulate_hcmem(df)

        # --- Compute HCMEM Accuracy ---
        actual_temp = last_row["Temperature"]
        hcmem_rmse = np.sqrt((actual_temp - hcmem_temp) ** 2)
        hcmem_accuracy = max(0, 100 - (hcmem_rmse / actual_temp * 100))

        print(f"\n🧠 HCMEM Model Accuracy: {hcmem_accuracy:.2f}% (RMSE: {hcmem_rmse:.2f})")

    else:
        print("⚠️ Model training failed. Please check input data.")

if __name__ == "__main__":
    main()
