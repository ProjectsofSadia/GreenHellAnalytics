import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="GreenHell Analytics",
    layout="wide"
)

# ---------------------------------------------------
# TITLE
# ---------------------------------------------------

st.title("🏁 GreenHell Analytics")
st.subheader("Nürburgring Motorsport Intelligence Dashboard")

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

try:
    df = pd.read_csv("data/cleaned/final_dataset.csv")

except Exception as e:
    st.error("Could not load dataset.")
    st.code(str(e))
    st.stop()

# ---------------------------------------------------
# SIDEBAR FILTERS
# ---------------------------------------------------

st.sidebar.header("Dashboard Filters")

selected_class = st.sidebar.multiselect(
    "Select Class",
    options=sorted(df["Class"].dropna().unique()),
    default=sorted(df["Class"].dropna().unique())
)

selected_manufacturer = st.sidebar.multiselect(
    "Select Manufacturer",
    options=sorted(df["Manufacturer"].dropna().unique()),
    default=sorted(df["Manufacturer"].dropna().unique())
)

# ---------------------------------------------------
# FILTER DATA
# ---------------------------------------------------

filtered_df = df[
    (df["Class"].isin(selected_class)) &
    (df["Manufacturer"].isin(selected_manufacturer))
]

# ---------------------------------------------------
# KPI METRICS
# ---------------------------------------------------

st.header("Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Cars",
    filtered_df["CarNo"].nunique()
)

col2.metric(
    "Total Classes",
    filtered_df["Class"].nunique()
)

col3.metric(
    "Manufacturers",
    filtered_df["Manufacturer"].nunique()
)

col4.metric(
    "Average Lap Time",
    round(filtered_df["LapTimeSeconds"].mean(), 2)
)

st.divider()

# ---------------------------------------------------
# TOP 10 FASTEST CARS
# ---------------------------------------------------

st.header("Top 10 Fastest Cars")

top10 = (
    filtered_df
    .sort_values("LapTimeSeconds")
    .head(10)
)

fig1 = px.bar(
    top10,
    x="TeamCarDetails",
    y="LapTimeSeconds",
    color="Manufacturer",
    hover_data=[
        "Position",
        "CarNo",
        "Class",
        "BestTime",
        "AverageKph"
    ],
    template="plotly_dark",
    title="Top 10 Fastest Qualifying Laps"
)

fig1.update_layout(
    xaxis_title="Car / Team",
    yaxis_title="Lap Time (Seconds)"
)

st.plotly_chart(fig1, use_container_width=True)

# ---------------------------------------------------
# CLASS DISTRIBUTION
# ---------------------------------------------------

st.header("Lap Time Distribution by Class")

fig2 = px.box(
    filtered_df,
    x="Class",
    y="LapTimeSeconds",
    color="Class",
    template="plotly_dark",
    title="Class Pace Distribution"
)

fig2.update_layout(
    yaxis_title="Lap Time (Seconds)"
)

st.plotly_chart(fig2, use_container_width=True)

# ---------------------------------------------------
# MANUFACTURER PERFORMANCE
# ---------------------------------------------------

st.header("Average Speed by Manufacturer")

manufacturer_speed = (
    filtered_df
    .groupby("Manufacturer")["AverageKph"]
    .mean()
    .reset_index()
    .sort_values("AverageKph", ascending=False)
)

fig3 = px.bar(
    manufacturer_speed,
    x="Manufacturer",
    y="AverageKph",
    color="Manufacturer",
    template="plotly_dark",
    title="Average Speed by Manufacturer"
)

fig3.update_layout(
    yaxis_title="Average Speed (kph)"
)

st.plotly_chart(fig3, use_container_width=True)

# ---------------------------------------------------
# MANUFACTURER PARTICIPATION
# ---------------------------------------------------

st.header("Manufacturer Participation")

manufacturer_count = (
    filtered_df["Manufacturer"]
    .value_counts()
    .reset_index()
)

manufacturer_count.columns = [
    "Manufacturer",
    "Cars"
]

fig4 = px.pie(
    manufacturer_count,
    names="Manufacturer",
    values="Cars",
    template="plotly_dark",
    title="Cars by Manufacturer"
)

st.plotly_chart(fig4, use_container_width=True)

# ---------------------------------------------------
# CLASS SUMMARY TABLE
# ---------------------------------------------------

st.header("Class Performance Summary")

class_table = (
    filtered_df
    .groupby("Class")
    .agg(
        Cars=("CarNo", "count"),
        AvgLapTime=("LapTimeSeconds", "mean"),
        FastestLap=("LapTimeSeconds", "min"),
        AvgSpeedKph=("AverageKph", "mean")
    )
    .reset_index()
    .sort_values("AvgLapTime")
)

st.dataframe(
    class_table,
    use_container_width=True
)

# ---------------------------------------------------
# FULL DATASET
# ---------------------------------------------------

st.header("Full Extracted Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True
)
