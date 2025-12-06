# modules/hcmem_model.py
import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error
from math import sqrt

def simulate_hcmem(df):
    """
    Simulated HCMEM (Hybrid Climate Monitoring & Entropy-Markov) model.
    Conceptual demonstration for weekly climate prediction.
    Includes:
    - Data normalization
    - Entropy-based weighting
    - Markov-like temperature trend smoothing
    """

    print("\n🧠 Running Simulated HCMEM Model (Weekly Prediction)...")

    # Validate input
    required_cols = ["Week", "Temperature", "Rainfall"]
    for col in required_cols:
        if col not in df.columns:
            print(f"⚠️ Missing required column: {col}")
            return None

    # Step 1: Normalize weekly climate data
    scaler = MinMaxScaler()
    df_scaled = scaler.fit_transform(df[["Temperature", "Rainfall"]])
    df_scaled = pd.DataFrame(df_scaled, columns=["Temperature", "Rainfall"])

    # Step 2: Entropy-based weighting (conceptual calculation)
    exp_temp = np.exp(df_scaled["Temperature"])
    weights = exp_temp / np.sum(exp_temp)
    weighted_rainfall = np.sum(weights * df_scaled["Rainfall"])

    # Step 3: Markov-like transition modeling (trend-based smoothing)
    last_temp = df["Temperature"].iloc[-1]
    avg_transition = np.mean(np.diff(df["Temperature"]))  # average weekly change
    predicted_temp = last_temp + avg_transition * np.random.uniform(0.9, 1.1)

    # Step 4: Simulated RMSE to show model evaluation
    rmse = sqrt(mean_squared_error(df["Temperature"], df_scaled["Temperature"]))

    print(f"\n🌦️ Weighted Rainfall Influence (Entropy-based): {weighted_rainfall:.3f}\n")
    print(f"🌡️ HCMEM Predicted Temperature (Next Week): {predicted_temp:.2f} °C\n")
    print(f"📊 Simulated RMSE (for conceptual evaluation): {rmse:.3f}")

    return predicted_temp
