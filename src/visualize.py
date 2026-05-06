import matplotlib.pyplot as plt
import os

def create_charts(df):

    os.makedirs("outputs", exist_ok=True)

    # Temperature Trend
    plt.figure(figsize=(10, 5))

    plt.plot(df["Temperature"], marker='o')

    plt.title("Temperature Forecast Trend")
    plt.xlabel("Forecast Points")
    plt.ylabel("Temperature (°C)")

    plt.tight_layout()

    plt.savefig("outputs/temperature_trend.png")

    plt.close()

    # Humidity Trend
    plt.figure(figsize=(10, 5))

    plt.plot(df["Humidity"], marker='o')

    plt.title("Humidity Forecast Trend")
    plt.xlabel("Forecast Points")
    plt.ylabel("Humidity (%)")

    plt.tight_layout()

    plt.savefig("outputs/humidity_trend.png")

    plt.close()