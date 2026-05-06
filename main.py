import os

from src.api import fetch_weather
from src.parser import parse_weather
from src.alerts import generate_alerts
from src.visualize import create_charts

def main():

    os.makedirs("reports", exist_ok=True)

    city = input("Enter City Name: ")

    print("\nFetching weather data...\n")

    data = fetch_weather(city)

    df = parse_weather(data)

    print("📊 Weather Forecast Data:\n")

    print(df.head())

    alerts = generate_alerts(df)

    print("\n⚠️ WEATHER ALERTS:\n")

    for alert in alerts:
        print(alert)

    # Save CSV report
    report_path = "reports/weather_report.csv"

    df.to_csv(report_path, index=False)

    # Create Charts
    create_charts(df)

    print("\n✅ Charts Generated")
    print("✅ Report Saved")
    print(f"📁 CSV Location: {report_path}")

if __name__ == "__main__":
    main()