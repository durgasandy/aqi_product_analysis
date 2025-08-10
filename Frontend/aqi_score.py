import streamlit as st
import pandas as pd
import requests



API_URL = "http://localhost:8000"  # Your FastAPI backend URL

st.title("City AQI, Population Density, and Income Data")

@st.cache_data
def fetch_data():
    try:
        resp = requests.get(f"{API_URL}/aqi/aqi_score")
        if resp.status_code == 200:
            json_resp = resp.json()
            # Extract the list inside the 'data' key
            data_list = json_resp.get("data", [])
            return pd.DataFrame(data_list)
        else:
            st.error(f"Failed to fetch data: {resp.status_code}")
            return pd.DataFrame()
    except Exception as e:
        st.error(f"Error fetching data: {e}")
        return pd.DataFrame()


def aqi_score_tab():

    df = fetch_data()

    if not df.empty:
        st.write("Data preview:")
        st.dataframe(df.head())

        city_list = df["area"].unique()
        selected_city = st.selectbox("Select a city", city_list)

        if selected_city:
            city_data = df[df["area"] == selected_city].iloc[0]

            st.write(f"**State:** {city_data['state']}")
            st.write(f"**Area (sq km):** {city_data['area_sq_km']}")
            st.write(f"**Population Density:** {city_data['population_density']*1000}")
            st.write(f"**Average AQI:** {city_data['avg_aqi']}")

            income = st.number_input("Enter income", min_value=0, step=1000)

            if st.button("Calculate AQI Score"):
    # Extract values (make sure they are numbers)
           
    
    # income is from number_input
    # Calculate risk score
                avg_aqi = float(city_data['avg_aqi'])
                population_density = float(city_data['population_density'])
    
                aqi_score = avg_aqi * population_density * income

                st.success(f"Saved: {selected_city} → Income: {income}")
                st.write(f"### City Risk Score: {aqi_score:.4f}")

            
    else:
        st.warning("No data available. Please check your backend.")