import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
from sklearn.preprocessing import StandardScaler

# --- Page Configuration ---
st.set_page_config(page_title="Customer Segmentation Dashboard", layout="wide")
st.title(":bar_chart: Customer Segmentation Analysis Dashboard")
st.markdown("## Explore and compare customer segments based on purchasing behavior.")

# --- Load Data and Model ---
@st.cache_resource
def load_data_and_model():
    df = pd.read_csv('clustered_data.csv')
    model = joblib.load('kmeans_model.pkl')
    return df, model

df, model = load_data_and_model()

# --- Sidebar ---
st.sidebar.header("Interactive Controls")
all_clusters = sorted(df['Cluster'].unique())
selected_cluster = st.sidebar.selectbox("Select a Customer Segment:", all_clusters)

# --- Main Dashboard ---
# 1. KPIs for the selected cluster
cluster_data = df[df['Cluster'] == selected_cluster]
st.subheader(f"📊 Profile of Segment: {selected_cluster}")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Number of Customers", len(cluster_data))
col2.metric("Avg. Recency (Days)", round(cluster_data['Recency'].mean(), 1))
col3.metric("Avg. Frequency", round(cluster_data['Frequency'].mean(), 1))
col4.metric("Avg. Monetary Value ($)", f"${round(cluster_data['Monetary'].mean(), 2)}")

# 2. Segment Distribution (Pie Chart)
st.subheader("Segment Distribution")
fig_pie = px.pie(df, names='Cluster', title='Proportion of Customers in Each Segment')
st.plotly_chart(fig_pie, use_container_width=True)

# 3. Feature Comparison Across Segments (Bar Chart)
st.subheader("Feature Comparison Across Segments")
avg_features = df.groupby('Cluster')[['Recency', 'Frequency', 'Monetary']].mean().reset_index()
fig_bar = px.bar(avg_features, x='Cluster', y=['Recency', 'Frequency', 'Monetary'], 
                 barmode='group', title="Average Recency, Frequency, and Monetary Value per Segment")
st.plotly_chart(fig_bar, use_container_width=True)