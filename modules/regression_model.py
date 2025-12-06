from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

def train_and_evaluate(df):
    """Train Multivariable Linear Regression model to predict Temperature."""

    required_cols = ["Week", "Rainfall", "Pressure", "Wind_Speed", "Temperature"]
    for col in required_cols:
        if col not in df.columns:
            print(f"⚠️ Missing column: {col}")
            return None, None

    # Define features (X) and target (y)
    X = df[["Week", "Rainfall", "Pressure", "Wind_Speed"]]
    y = df["Temperature"]

    # ✅ Normalize data
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = LinearRegression()

    # If small dataset, use full data for training
    if len(df) < 30:
        model.fit(X_scaled, y)
        y_pred = model.predict(X_scaled)
    else:
        from sklearn.model_selection import train_test_split
        X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        y = y_test  # align target

    # Compute metrics
    mae = mean_absolute_error(y, y_pred)
    rmse = np.sqrt(mean_squared_error(y, y_pred))
    r2 = r2_score(y, y_pred)

    print("\n📊 Model Performance (Multivariable Regression):")
    print(f"MAE: {mae:.2f}")
    print(f"RMSE: {rmse:.2f}")
    print(f"R² Score: {r2:.2f}")

    return model, scaler

