import streamlit as st
import pandas as pd

# ---------- Data ----------
st.title("Competitor Feature Gap Matrix")
def feature_matrix_tab():
    data = [
        ["Philips", "Mid-Premium", "HEPA H13, Carbon, Pre-filter", 
        "App, AQI display, auto mode", 
        "No anti-bacterial filter, no oscillation or voice control"],
        
        ["Dyson", "Premium", "HEPA H13, Carbon, Anti-bacterial", 
        "App, Voice, AQI, oscillation", 
        "No UV sterilization, high energy use, premium price"],
        
        ["Coway", "Mid-level", "High-Efficiency HEPA, Carbon", 
        "Real-time monitor, filter longevity", 
        "No UV or oscillation, limited voice control"],
        
        ["Sharp", "Mid-segment", "HEPA, Carbon, Plasmacluster Ion", 
        "Real-time AQI, energy-efficient", 
        "No advanced app controls, no voice control"],
        
        ["Blueair", "Premium", "HEPASilent, Pre-filter, Carbon", 
        "Silent operation, easy controls", 
        "Lacks AQI display, advanced smart sensors, no UV stage"],
        
        ["Honeywell", "Mid-segment", "HEPA, Carbon, Pre-filter", 
        "Auto mode, AQI, energy-efficient", 
        "No voice control or oscillation"],
        
        ["Panasonic", "Mid-Premium", "Multi-stage (HEPA, Carbon, UV)", 
        "Sensors, auto mode", 
        "No voice control or oscillation"],
        
        ["Mi (Xiaomi)", "Budget", "HEPA, Pre-filter, Carbon", 
        "App, AQI, voice", 
        "No anti-bacterial or UV, limited voice control"],
        
        ["Eureka Forbes", "Budget-Mid", "HEPA, Carbon, anti-bacterial", 
        "App, real-time AQI", 
        "No UV, no oscillation or voice control"],
        
        ["UBreathe", "Niche", "Plant-based, HEPA, Carbon", 
        "App, filter health monitor", 
        "Plant-based filter efficacy less proven, limited smart features"]
    ]

    # ---------- DataFrame ----------
    df = pd.DataFrame(data, columns=[
        "Brand", "Price Range", "Filtration Stages", "Smart Features", "Major Feature Gaps"
    ])

    # ---------- Streamlit UI ----------
   
    st.markdown("""
    This table compares **air purifier brands** on price, filtration, smart features, and key feature gaps.
    """)

    # Display Styled DataFrame
    st.dataframe(df, use_container_width=True)