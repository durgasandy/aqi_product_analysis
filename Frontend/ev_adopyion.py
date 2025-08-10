import streamlit as st
import pandas as pd
import plotly.express as px

# Sample data
def ev_tab():
    data = [
        {"category": "Top 5 EV States", "state": None, "avg_aqi": 94.54, "ev_count": None, "sort_order": 1},
        {"category": "Other States", "state": None, "avg_aqi": 103.84, "ev_count": None, "sort_order": 2},
        {"category": "Top 5 State Detail", "state": "Karnataka", "avg_aqi": 62.67, "ev_count": 837, "sort_order": 3},
        {"category": "Top 5 State Detail", "state": "Maharashtra", "avg_aqi": 103.64, "ev_count": 739, "sort_order": 3},
        {"category": "Top 5 State Detail", "state": "Gujarat", "avg_aqi": 110.63, "ev_count": 701, "sort_order": 3},
        {"category": "Top 5 State Detail", "state": "Rajasthan", "avg_aqi": 127.99, "ev_count": 692, "sort_order": 3},
        {"category": "Top 5 State Detail", "state": "Tamil Nadu", "avg_aqi": 67.76, "ev_count": 678, "sort_order": 3}
    ]

    # Convert to DataFrame
    df = pd.DataFrame(data)

    # Title
    st.title("EV States & AQI Dashboard")

    # Display Summary
    st.subheader("Summary Categories")
    summary_df = df[df["state"].isnull()].drop(columns=["state", "ev_count"])
    st.table(summary_df)

    # Display Top 5 State Details
    st.subheader("Top 5 EV States - Details")
    top5_df = df[df["category"] == "Top 5 State Detail"]

    # Show Table
    st.dataframe(top5_df)

    # Plot AQI per state
    st.subheader("Average AQI by State")
    fig_aqi = px.bar(top5_df, x="state", y="avg_aqi", title="Average AQI of Top 5 EV States",
                    text="avg_aqi", color="avg_aqi", color_continuous_scale="Viridis")
    st.plotly_chart(fig_aqi)

    # Plot EV count per state
    st.subheader("EV Count by State")
    fig_ev = px.bar(top5_df, x="state", y="ev_count", title="EV Count of Top 5 States",
                    text="ev_count", color="ev_count", color_continuous_scale="Blues")
    st.plotly_chart(fig_ev)
