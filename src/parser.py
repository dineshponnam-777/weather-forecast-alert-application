import pandas as pd

def parse_weather(data):

    records = []

    for item in data["list"]:

        records.append({
            "Date": pd.to_datetime(item["dt_txt"]).date(),
            "Temperature": item["main"]["temp"],
            "Humidity": item["main"]["humidity"],
            "Weather": item["weather"][0]["main"]
        })

    df = pd.DataFrame(records)

    return df