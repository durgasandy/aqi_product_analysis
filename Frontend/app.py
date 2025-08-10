import streamlit as st
st.set_page_config(page_title="AQI Dashboard", layout="wide")

from aqi_top_5_bottom_5 import top_bottom_tab
from bengaluru_air_quality import bengaluru_air_tab
from ev_adopyion import ev_tab
from month_wise_high import month_tab
from prominent_pollutants import pollutants_tab
from top_illness import illness_tab
from weekend import weekend_tab
from aqi_score import aqi_score_tab
from feature_gap_matrix import feature_matrix_tab


st.sidebar.title("Navigation")
selected_page = st.sidebar.radio("Go to", [
    "Top & Bottom AQI",
    "Prominent Pollutants",
    "Weekend Analysis",
    "Bengaluru AQI",
    "Month-wise AQI",
    "Top Illness",
    "EV Adoption", 
    "AQI Score"  ,
    "Feature Matrix",
])

if selected_page == "Top & Bottom AQI":
    top_bottom_tab()

elif selected_page == "Bengaluru AQI":
    bengaluru_air_tab()

elif selected_page == "EV Adoption":
    ev_tab()

elif selected_page == "Month-wise AQI":
    month_tab()

elif selected_page == "Prominent Pollutants":
    pollutants_tab()

elif selected_page == "Top Illness":
    illness_tab()

elif selected_page == "Weekend Analysis":
    weekend_tab()

elif selected_page ==  "AQI Score" :
    aqi_score_tab()

elif selected_page ==  "Feature Matrix" :
    feature_matrix_tab()