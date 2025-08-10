import sys
import streamlit as st
import pandas as pd
import requests
import plotly.express as px
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

API_URL = "http://localhost:8000"
def pollutants_tab():
    st.title("Top 2 and Bottom 2 Prominent Pollutants for each State of Southern India")
    selected_state = st.selectbox(
        "Select State Data to View:",
        options=["Tamil Nadu", "Kerala","Karnataka","Telangana","Andhra Pradesh"],
        index=0  # Default is Tamil Nadu
    )

    response = requests.get(f"{API_URL}/aqi/prominent_pollutant")
    if response.status_code==200:
        data=response.json()
        df = pd.DataFrame(data, columns=["state", "prominent_pollutants", "count", "rank_type"])
        df_state = df[df["state"] == selected_state]
        st.subheader(f"{selected_state}: Top 2 and Bottom 2 Pollutants (2022-2025)")
        st.dataframe(df_state)

        fig = px.bar(
            df_state,
            x="prominent_pollutants",
            y="count",
            color="rank_type",
            barmode="group",
            title=f"Pollutant Trends in {selected_state}",
            text="count"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.error("Failed to fetch data")