import matplotlib.pyplot as plt

def plot_climate_trends(df):
    """Visualize Temperature, Rainfall, Pressure, and Wind Speed over time in separate graphs."""

    print("\n📈 Visualizing Climate Trends...")

    # --- First Graph: Temperature, Rainfall, and Wind Speed ---
    plt.figure(figsize=(10, 6))
    plt.plot(df["Week"], df["Temperature"], marker="o", label="Temperature (°C)", color="red")
    plt.plot(df["Week"], df["Rainfall"], marker="s", label="Rainfall (mm)", color="blue")
    plt.plot(df["Week"], df["Wind_Speed"], marker="D", label="Wind Speed (km/h)", color="green")
    plt.title("Weekly Climate Trends - Temperature, Rainfall, and Wind Speed")
    plt.xlabel("Week")
    plt.ylabel("Values")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    # --- Second Graph: Air Pressure ---
    plt.figure(figsize=(10, 5))
    plt.plot(df["Week"], df["Pressure"], marker="^", label="Air Pressure (hPa)", color="orange")
    plt.title("Weekly Air Pressure Trends")
    plt.xlabel("Week")
    plt.ylabel("Air Pressure (hPa)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
