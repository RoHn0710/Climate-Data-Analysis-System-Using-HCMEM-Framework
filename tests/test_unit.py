import sys, os
# Ensure project root is on sys.path (works even if run from outside)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pandas as pd
from modules.regression_model import train_and_evaluate
from modules.data_collection import collect_data

def test_train_and_evaluate():
    df = pd.DataFrame({
        "Week": [1, 2, 3, 4],
        "Rainfall": [1.2, 0.5, 2.3, 0.7],
        "Pressure": [1005, 1007, 1006, 1008],
        "Wind_Speed": [12, 13, 11, 14],
        "Temperature": [30, 29, 28, 30]
    })
    model = train_and_evaluate(df)
    assert model is not None
    print("✅ train_and_evaluate() passed.")

def test_collect_data():
    df = collect_data(update_type="weekly")
    assert df is not None
    print("✅ collect_data() passed.")

if __name__ == "__main__":
    test_train_and_evaluate()
    test_collect_data()
