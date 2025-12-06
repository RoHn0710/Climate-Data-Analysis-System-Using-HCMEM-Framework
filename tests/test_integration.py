import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))  # enable importing modules

from modules.data_collection import collect_data
from modules.data_preprocessing import load_data
from modules.regression_model import train_and_evaluate
import pandas as pd

def test_integration_data_to_model():
    """Integration test: Ensure collected data can flow through preprocessing and model training."""
    print("\n🔄 Running Integration Test...")

    # Step 1: Collect weekly data
    collected_df = collect_data(update_type="weekly")
    assert collected_df is not None, "❌ Data collection failed"

    # Step 2: Load cleaned data
    df = load_data("data/climate.csv")
    assert not df.empty, "❌ Data loading failed — DataFrame is empty"

    # Step 3: Train model on loaded data
    model = train_and_evaluate(df[["Week", "Rainfall", "Pressure", "Wind_Speed", "Temperature"]])
    assert model is not None, "❌ Model training failed"

    print("✅ Integration Test Passed: Modules work together successfully!")

if __name__ == "__main__":
    test_integration_data_to_model()
