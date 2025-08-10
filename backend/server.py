from unittest import result
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from .db_helper import compare_ev_adoption_and_aqi, fetch_air_quality_status_bengaluru, fetch_top5_aqi_value, fetch_bottom_5_aqi_value, fetch_top_diseases_with_aqi, fetch_weekend_avg_aqi_metros, fetch_worst_aqi_months_top_states, get_state_pop_den_data,get_top_bottom_pollutants

app = FastAPI()

@app.get("/aqi/top5")
def get_top5_aqi():
    return fetch_top5_aqi_value()

@app.get("/aqi/bottom5")
def get_bottom5_aqi():
    return fetch_bottom_5_aqi_value()

@app.get("/aqi/prominent_pollutant")
def get_prominent_pollutant():
    data = get_top_bottom_pollutants()
    return data
    

@app.get("/aqi/weekend_proj")
def get_weekend_avg_aqi_metros():
    return fetch_weekend_avg_aqi_metros()

@app.get("/aqi/worst_month")
def get_worst_aqi_months_top_states():
    return fetch_worst_aqi_months_top_states()

@app.get("/aqi/air_quality_status_bengaluru")
def get_air_quality_status_bengaluru():
    return fetch_air_quality_status_bengaluru()    

@app.get("/aqi/top_illness")
def get_top_diseases_with_aqi():
    return fetch_top_diseases_with_aqi()

@app.get("/aqi/ev_adoption")
def get_ev_adoption_and_aqi():
    result= compare_ev_adoption_and_aqi() 
    return {"data": result}

@app.get("/aqi/aqi_score")
def get_state_pop_den():
    result= get_state_pop_den_data() 
    return {"data": result}