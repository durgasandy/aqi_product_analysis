import sys
import streamlit as st
import pandas as pd
import requests
import plotly.express as px
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

API_URL = "http://localhost:8000"
def bengaluru_air_tab():
    st.title("air quality status counts for Bengaluru from Mar to May 2025 ")


    response = requests.get(f"{API_URL}/aqi/air_quality_status_bengaluru")
    if response.status_code==200:
        data=response.json()
        df = pd.DataFrame(data, columns=["air_quality_status", "day_count"])
    
        st.dataframe(df)
            # Plot
        fig = px.bar(
            df,
            x="air_quality_status",
            y="day_count",
            barmode="group",
            color="day_count",
            title="air_quality_status_bengaluru",
            text="air_quality_status"
        )
        st.plotly_chart(fig, use_container_width=True)
        fig = px.pie(
        df,
        names="air_quality_status",     # Categories
        values="day_count",             # Numerical values
        title="Air Quality Status - Bengaluru (Mar–May 2025)",
        hole=0.4                         # Optional: makes it a donut chart
)

        fig.update_traces(textinfo='percent+label')  # Show labels + percentages

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.error("Failed to fetch data ")