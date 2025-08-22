# aqi_analysis
# 🌍 Air Quality Index (AQI) Analysis – AirPure Innovations  
**Codebasics Resume Challenge 16 – Data Analytics & ML with Streamlit + FastAPI**

---

## 📌 Project Overview  
AirPure Innovations is a startup born out of the air quality crisis in India, where **14 cities rank among the world’s top 20 most polluted urban centers**.  

Before investing in R&D and production of air purifiers, the company needed **data-driven insights** on:  

- Which regions face the worst AQI levels?  
- What pollutants dominate across states?  
- Do weekends improve air quality in metros?  
- Which months consistently show hazardous AQI?  
- How does **EV adoption** correlate with AQI improvement?  
- Which demographic groups and illnesses are most impacted?  

This project provides a **Streamlit dashboard** with interactive visualizations and a **FastAPI backend** for AQI score calculations and analytics.  

---

## ⚙️ Tech Stack  
- **Python**: Data analysis & model building  
- **Pandas, NumPy**: Data cleaning, transformation, feature engineering  
- **Matplotlib**: Data visualization (static plots)  
- **Streamlit**: Interactive dashboard for AQI analytics  
- **FastAPI**: Backend service for AQI score calculations  
- **Jupyter Notebook**: Exploratory data analysis  

---

## 📊 Features & Visualizations  

✅ **Top & Bottom AQI Areas** – Identify the most and least polluted areas  
✅ **Prominent Pollutants** – State-wise pollutant dominance (PM2.5, PM10, NO₂, SO₂, CO)  
✅ **Weekend vs Weekday AQI** – Metro city air quality comparison  
✅ **Month-wise AQI Trends** – Identify worst months across states  
✅ **Bengaluru AQI Case Study** – Air quality categories (Good, Moderate, etc.)  
✅ **AQI Score Calculator** – Enter income & demographics → predict AQI impact score  
✅ **EV Adoption Impact** – Correlation between EV penetration and AQI improvement  
✅ **Feature Matrix** – Summarized insights for business decision-making  

---

## 📷 Dashboard Screenshots  

### AQI Score Calculator  
![AQI Score](/Users/durga/Desktop/durga_training_codebasics_io/resume_challenge/project/images/Aqi_score.png)  

### Month-wise AQI Trends  
![Monthly AQI](monthly aqi.png)  

### Bengaluru AQI Distribution  
![Bengaluru AQI](/Users/durga/Desktop/durga_training_codebasics_io/resume_challenge/project/images/bengaluru aqi.png)  

### Weekday vs Weekend AQI  
![Weekend Analysis](/Users/durga/Desktop/durga_training_codebasics_io/resume_challenge/project/images/Weekend_Analysis.png)  

### Top 5 States by AQI  
![TOP 5 AQI](/Users/durga/Desktop/durga_training_codebasics_io/resume_challenge/project/images/Top5 state with high AQi.png)  

---

## 🚀 Installation & Usage  

1️⃣ Clone the repo  
```bash
git clone https://github.com/yourusername/aqi-analysis.git
cd aqi-analysis

2️⃣ Create & activate virtual environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate 

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Run FastAPI backend
uvicorn backend.server:app --reload

5️⃣ Launch Streamlit dashboard
streamlit run Frontend/app.py