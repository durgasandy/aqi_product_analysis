import sys
import streamlit as st
import pandas as pd
import requests
import plotly.express as px
import os
import plotly.graph_objects as go   
import streamlit as st
from PIL import Image

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

API_URL = "http://localhost:8000"

def top_bottom_tab():
   
    st.title("Top 5 and Bottom 5 Areas with Highest Average AQI")
# Load the image
    image_path = "/Users/durga/Desktop/durga_training_codebasics_io/resume_challenge/project/India and pm2 image.jpg"
    image = Image.open(image_path)

# Display the image in Streamlit app
    st.image(image, caption="Annual PM2.5 Concentration in India", use_container_width=True)
    
   

    option = st.selectbox(
        "Select AQI Data to View:",
        options=["Top_5", "Bottom_5"],
        index=0
    )

    try:
        if option == "Top_5":
            response = requests.get(f"{API_URL}/aqi/top5")
            st.subheader("Top 5 Areas with Highest Average AQI")
        else:
            response = requests.get(f"{API_URL}/aqi/bottom5")
            st.subheader("Bottom 5 Areas with Lowest Average AQI")

        if response.status_code == 200:
            data = response.json()
            df = pd.DataFrame(data, columns=["area", "avg_aqi"])
            st.dataframe(df)

            top_colors = ['crimson', 'indianred', 'firebrick', 'orangered', 'darkred']
            bottom_colors = ['darkgreen', 'seagreen', 'mediumseagreen', 'forestgreen', 'limegreen']

# Choose color based on selection
            bar_colors = top_colors if option == "top_5" else bottom_colors

# Create thinner bar chart
            fig = go.Figure(data=[
            go.Bar(
            x=df["area"],
            y=df["avg_aqi"],
        text=df["avg_aqi"].round(1),
        textposition="auto",
        marker_color=bar_colors,
        width=0.2  # Adjust for thinner bars
    )
])

            fig.update_layout(title="AQI by Area", xaxis_title="Area", yaxis_title="Average AQI")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.error("Failed to fetch data from API.")

    except requests.exceptions.RequestException as e:
        st.error(f"API error: {e}")
