def generate_alerts(df):

    alerts = []

    if df["Temperature"].max() > 35:
        alerts.append("🔥 High Temperature Alert")

    if "Rain" in df["Weather"].values:
        alerts.append("🌧️ Rain Alert")

    if df["Humidity"].mean() > 80:
        alerts.append("💧 High Humidity Alert")

    if len(alerts) == 0:
        alerts.append("✅ No Major Alerts")

    return alerts