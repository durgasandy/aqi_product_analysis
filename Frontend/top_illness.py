import streamlit as st
import pandas as pd
import plotly.express as px
import requests

API_URL = "http://localhost:8000"
def illness_tab():

    st.title("Top 2 Diseases per State with Average AQI (Last 3 Years)")

    # Call your FastAPI endpoint
    response = requests.get(f"{API_URL}/aqi/top_illness")
    if response.status_code == 200:
        data = response.json()
        df = pd.DataFrame(data, columns=["state", "disease_illness_name", "total_cases", "avg_aqi"])
       

        st.dataframe(df)

        # Plotly Express Faceted Bar Plot
        fig = px.bar(
            df,
            x="disease_illness_name",
            y="avg_aqi",
            color="state",  # Unique color per state
            facet_col="state",
            facet_col_wrap=6,  # Controls number of plots per row
            text="avg_aqi",
            title="Top 2 Diseases per State with Avg AQI"
        )

        # Optional: improve layout
        fig.update_traces(texttemplate='%{text:.2s}', textposition='outside')
        fig.update_layout(height=1600, showlegend=False)
        fig.for_each_annotation(lambda a: a.update(text=a.text.split("=")[-1]))  # Clean facet titles

        st.plotly_chart(fig, use_container_width=True)
    else:
        st.error("Failed to fetch data from API.")
