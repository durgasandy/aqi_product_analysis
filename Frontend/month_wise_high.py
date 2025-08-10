import sys
import streamlit as st
import pandas as pd
import requests
import plotly.express as px
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

API_URL = "http://localhost:8000"
def month_tab():
    st.title("Months consistently show the worst air quality across Indian states ")


    response = requests.get(f"{API_URL}/aqi/worst_month")
    if response.status_code==200:
        data=response.json()
        df = pd.DataFrame(data, columns=["state", "month_name","consistent_avg_aqi"])
    
        st.dataframe(df)

        # Plot
        fig = px.bar(
            df,
            x="state",
            y="consistent_avg_aqi",
            color="month_name",
            barmode="group",
            title="Worst AQI Month by State",
            text="month_name"
        )
        st.plotly_chart(fig, use_container_width=True)

    else:
        st.error("Failed to fetch data from FastAPI backend")