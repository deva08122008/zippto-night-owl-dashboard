
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Zippto Night Owl Dashboard",
    page_icon="🌙",
    layout="wide"
)

# Load data
df = pd.read_csv("zippto_public_dashboard.csv")

# Dashboard title
st.title("🌙 Zippto Night Owl Analytics")
st.caption("Night vs Day Business Performance Analysis")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

city = st.sidebar.selectbox(
    "Select City",
    ["All"] + sorted(df["city"].unique().tolist())
)

hour = st.sidebar.selectbox(
    "Select Hour Band",
    ["All"] + sorted(df["hour_band"].unique().tolist())
)

week = st.sidebar.selectbox(
    "Select Week",
    ["All"] + sorted(df["week"].unique().tolist())
)

group = st.sidebar.selectbox(
    "Experiment Group",
    ["All"] + sorted(df["experiment_group"].unique().tolist())
)

# Apply filters
filtered = df.copy()

if city != "All":
    filtered = filtered[filtered["city"] == city]

if hour != "All":
    filtered = filtered[filtered["hour_band"] == hour]

if week != "All":
    filtered = filtered[filtered["week"] == week]

if group != "All":
    filtered = filtered[filtered["experiment_group"] == group]

# KPI calculations
total_orders = filtered["total_orders"].sum()
total_gmv = filtered["total_gmv"].sum()
total_revenue = filtered["total_net_revenue"].sum()
total_contribution = filtered["total_contribution"].sum()

# KPI cards
st.subheader("Business Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Orders", f"{total_orders:,.0f}")
c2.metric("Total GMV", f"₹{total_gmv:,.0f}")
c3.metric("Net Revenue", f"₹{total_revenue:,.0f}")
c4.metric("Contribution", f"₹{total_contribution:,.0f}")

# Orders by hour band
st.subheader("Day vs Night Orders")

hour_data = (
    filtered.groupby("hour_band", as_index=False)
    ["total_orders"].sum()
)

fig1 = px.bar(
    hour_data,
    x="hour_band",
    y="total_orders",
    color="hour_band",
    title="Orders: Day vs Night",
    text_auto=True
)

st.plotly_chart(fig1, use_container_width=True)

# City-wise orders
st.subheader("City-wise Order Performance")

city_data = (
    filtered.groupby("city", as_index=False)
    ["total_orders"].sum()
)

fig2 = px.bar(
    city_data,
    x="city",
    y="total_orders",
    color="city",
    title="Orders by City",
    text_auto=True
)

st.plotly_chart(fig2, use_container_width=True)

# Weekly demand
st.subheader("Weekly Night Demand")

night_data = filtered[filtered["hour_band"] == "Night"]

weekly_data = (
    night_data.groupby("week", as_index=False)
    ["total_orders"].sum()
)

fig3 = px.line(
    weekly_data,
    x="week",
    y="total_orders",
    markers=True,
    title="Weekly Night Orders"
)

st.plotly_chart(fig3, use_container_width=True)

# Experiment comparison
st.subheader("Experiment Group Comparison")

experiment_data = (
    filtered.groupby("experiment_group", as_index=False)
    ["total_orders"].sum()
)

fig4 = px.bar(
    experiment_data,
    x="experiment_group",
    y="total_orders",
    color="experiment_group",
    title="Free Delivery vs Control",
    text_auto=True
)

st.plotly_chart(fig4, use_container_width=True)

# Contribution comparison
st.subheader("Contribution by Hour Band")

cm_data = (
    filtered.groupby("hour_band", as_index=False)
    ["total_contribution"].sum()
)

fig5 = px.bar(
    cm_data,
    x="hour_band",
    y="total_contribution",
    color="hour_band",
    title="Contribution Margin: Day vs Night",
    text_auto=True
)

st.plotly_chart(fig5, use_container_width=True)

# Data table
st.subheader("Filtered Business Data")
st.dataframe(filtered, use_container_width=True)

st.success("Zippto dashboard loaded successfully!")
