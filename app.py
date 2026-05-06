import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_option_menu import option_menu

from src.api import fetch_weather
from src.parser import parse_weather
from src.alerts import generate_alerts

# -----------------------------------
# PAGE CONFIG
# -----------------------------------
st.set_page_config(
    page_title="Weather Analytics Dashboard",
    page_icon="🌦️",
    layout="wide"
)

# -----------------------------------
# CUSTOM CSS
# -----------------------------------
st.markdown("""
<style>

.main {
    background-color: #f5f7fa;
}

.metric-card {
    background-color: white;
    padding: 20px;
    border-radius: 10px;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.1);
}

h1, h2, h3 {
    color: #1f2937;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# SIDEBAR
# -----------------------------------
with st.sidebar:

    st.title("🌍 Weather Dashboard")

    selected = option_menu(
        menu_title="Navigation",
        options=["Dashboard", "Forecast Data"],
        icons=["cloud-sun", "table"],
        default_index=0
    )

    city = st.text_input("Enter City", "Hyderabad")

# -----------------------------------
# FETCH DATA
# -----------------------------------
try:

    data = fetch_weather(city)

    df = parse_weather(data)

    alerts = generate_alerts(df)

    # -----------------------------------
    # TITLE
    # -----------------------------------
    st.title("🌦️ Weather Forecast & Alert System")

    st.markdown(f"### 📍 City: {city}")

    # -----------------------------------
    # KPI CARDS
    # -----------------------------------
    avg_temp = round(df["Temperature"].mean(), 2)
    max_temp = df["Temperature"].max()
    avg_humidity = round(df["Humidity"].mean(), 2)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "🌡️ Avg Temperature",
        f"{avg_temp} °C"
    )

    col2.metric(
        "🔥 Max Temperature",
        f"{max_temp} °C"
    )

    col3.metric(
        "💧 Avg Humidity",
        f"{avg_humidity} %"
    )

    # -----------------------------------
    # ALERTS
    # -----------------------------------
    st.subheader("⚠️ Weather Alerts")

    for alert in alerts:
        st.warning(alert)

    # -----------------------------------
    # TEMPERATURE CHART
    # -----------------------------------
    st.subheader("📈 Temperature Forecast Trend")

    fig1 = px.line(
        df,
        x="Date",
        y="Temperature",
        markers=True,
        title="Temperature Forecast"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # -----------------------------------
    # HUMIDITY CHART
    # -----------------------------------
    st.subheader("💧 Humidity Forecast Trend")

    fig2 = px.line(
        df,
        x="Date",
        y="Humidity",
        markers=True,
        title="Humidity Forecast"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # -----------------------------------
    # WEATHER DISTRIBUTION
    # -----------------------------------
    st.subheader("☁️ Weather Condition Distribution")

    weather_count = df["Weather"].value_counts().reset_index()

    weather_count.columns = ["Weather", "Count"]

    fig3 = px.pie(
        weather_count,
        names="Weather",
        values="Count",
        title="Weather Conditions"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # -----------------------------------
    # DATA TABLE
    # -----------------------------------
    if selected == "Forecast Data":

        st.subheader("📋 Forecast Data Table")

        st.dataframe(df)

    # -----------------------------------
    # DOWNLOAD BUTTON
    # -----------------------------------
    csv = df.to_csv(index=False).encode('utf-8')

    st.download_button(
        label="📥 Download Forecast CSV",
        data=csv,
        file_name="weather_forecast.csv",
        mime="text/csv"
    )

except Exception as e:

    st.error(f"Error: {e}")