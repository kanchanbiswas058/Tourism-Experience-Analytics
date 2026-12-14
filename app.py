
import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Tourism Experience Analytics",
    page_icon="🌍",
    layout="wide"
)

BASE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE, "Cleaned_Data", "Tourism_Final_Analysis.csv")

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

st.title("🌍 Tourism Experience Analytics")
st.caption("Tourism insights, visitor behaviour and attraction performance")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

years = sorted(df["VisitYear"].dropna().unique().tolist())
modes = sorted(df["VisitMode"].dropna().unique().tolist())
categories = sorted(df["AttractionType"].dropna().unique().tolist())

selected_years = st.sidebar.multiselect(
    "Select Year", years, default=years
)

selected_modes = st.sidebar.multiselect(
    "Select Visit Mode", modes, default=modes
)

selected_categories = st.sidebar.multiselect(
    "Select Attraction Category", categories, default=categories
)

filtered = df[
    df["VisitYear"].isin(selected_years) &
    df["VisitMode"].isin(selected_modes) &
    df["AttractionType"].isin(selected_categories)
]

# KPI cards
st.subheader("Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Visits", f"{len(filtered):,}")
c2.metric("Unique Visitors", f"{filtered['UserId'].nunique():,}")
c3.metric("Attractions", f"{filtered['AttractionId'].nunique():,}")
c4.metric(
    "Average Rating",
    f"{filtered['Rating'].mean():.2f}" if len(filtered) else "N/A"
)

st.divider()

# Charts
left, right = st.columns(2)

with left:
    st.subheader("Top 10 Popular Attractions")
    top_attractions = (
        filtered["Attraction"].value_counts().head(10)
    )
    st.bar_chart(top_attractions)

with right:
    st.subheader("Visitor Distribution by Visit Mode")
    mode_data = filtered["VisitMode"].value_counts()
    st.bar_chart(mode_data)

left, right = st.columns(2)

with left:
    st.subheader("Average Rating by Category")
    rating_data = (
        filtered.groupby("AttractionType")["Rating"]
        .mean().sort_values(ascending=False)
    )
    st.bar_chart(rating_data)

with right:
    st.subheader("Year-wise Tourism Trends")
    yearly = (
        filtered.groupby("VisitYear")
        .size().rename("Total Visits")
    )
    st.line_chart(yearly)

# Detailed data
st.subheader("Tourism Data Overview")
st.dataframe(filtered.head(100), use_container_width=True)

# Model performance
st.divider()
st.subheader("Machine Learning Model Performance")

m1, m2 = st.columns(2)

with m1:
    st.markdown("**Rating Prediction — Random Forest Regression**")
    st.write("R² Score: 0.069")
    st.write("MAE: 0.730")

with m2:
    st.markdown("**Visit Mode Prediction — Random Forest Classification**")
    st.write("Accuracy: 40.6%")
    st.write("Weighted F1: 0.418")

st.caption(
    "Model performance is limited and should be interpreted accordingly."
)
