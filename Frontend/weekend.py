import streamlit as st
import pandas as pd
import requests
import plotly.express as px
import matplotlib.pyplot as plt

# Backend API endpoint
API_URL = "http://localhost:8000/aqi/weekend_proj"

def weekend_tab():
    st.title("Weekday vs Weekend AQI in Metro Cities")

    try:
        response = requests.get(API_URL)
        if response.status_code == 200:
            data = response.json()
            df = pd.DataFrame(data, columns=["area", "weekend_avg_aqi", "weekday_avg_aqi"])
            st.dataframe(df)
            if not df.empty:
                # Plotting
                plt.figure(figsize=(14, 6))
                plt.plot(df["area"], df["weekday_avg_aqi"], marker='o', linestyle='--', color='gold', label='Weekday')
                plt.plot(df["area"], df["weekend_avg_aqi"], marker='o', linestyle='-', color='green', label='Weekend')

                plt.title("Weekday vs Weekend AQI Trend by City")
                plt.xlabel("City")
                plt.ylabel("Average AQI")
                plt.xticks(rotation=45)
                plt.grid(True)
                plt.legend(title="Day Type")

                st.pyplot(plt.gcf())
            else:
                st.warning("Received empty data from backend.")
        else:
            st.error(f"API Error: {response.status_code}")
    except Exception as e:
        st.error(f"Request failed: {e}")
