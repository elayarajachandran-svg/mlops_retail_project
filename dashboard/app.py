import streamlit as st
import requests
import pandas as pd
import plotly.express as px

# --- Page Configuration ---
st.set_page_config(
    page_title="Retail Insights Dashboard",
    page_icon="🛒",
    layout="wide"
)

# --- API Base URL ---
API_URL = "http://127.0.0.1:8000"

# --- Helper Function to Fetch Data ---
@st.cache_data(ttl=600)  # Cache data for 10 minutes
def fetch_data(endpoint):
    try:
        response = requests.get(f"{API_URL}/{endpoint}")
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Could not fetch data from API: {e}")
        return None

# --- Main Dashboard ---
st.title("🛒 Retail Store & Customer Insights")

# --- Key Performance Indicators (KPIs) ---
st.header("Key Performance Indicators")
col1, col2 = st.columns(2)

# Store Performance
with col1:
    st.subheader("Store Performance (by Revenue)")
    store_data = fetch_data("kpi/store-performance")
    if store_data:
        df_store = pd.DataFrame.from_dict(store_data, orient='index').sort_values('total_revenue', ascending=False)
        fig = px.bar(df_store, x=df_store.index, y='total_revenue', title="Total Revenue per Shopping Mall", labels={'index': 'Shopping Mall'})
        st.plotly_chart(fig, use_container_width=True)

# Payment Methods
with col2:
    st.subheader("Payment Method Distribution")
    payment_data = fetch_data("kpi/payment-methods")
    if payment_data:
        df_payment = pd.DataFrame(list(payment_data.items()), columns=['Method', 'Percentage'])
        fig = px.pie(df_payment, names='Method', values='Percentage', title="Popularity of Payment Methods")
        st.plotly_chart(fig, use_container_width=True)

st.divider()

# --- Customer Segmentation & Analysis ---
st.header("Customer Analysis")
customer_id = st.text_input("Enter Customer ID to check RFM Segment (e.g., C241288):", "C241288")
if st.button("Get Segment"):
    if customer_id:
        segment_data = fetch_data(f"customers/segment/{customer_id}")
        if segment_data and 'segment' in segment_data:
            st.success(f"Customer **{customer_id}** belongs to the **{segment_data['segment']}** segment.")
        else:
            st.error("Customer ID not found.")

st.divider()

# --- Sales Forecasting ---
st.header("Future Sales Forecast")
forecast_data = fetch_data("trends/sales-forecast")
if forecast_data:
    df_forecast = pd.DataFrame(forecast_data)
    df_forecast['ds'] = pd.to_datetime(df_forecast['ds'])
    fig = px.line(df_forecast, x='ds', y='yhat', title="Next 12 Months Sales Forecast", labels={'ds': 'Date', 'yhat': 'Predicted Revenue'})
    fig.add_scatter(x=df_forecast['ds'], y=df_forecast['yhat_upper'], fill='tonexty', mode='lines', line_color='rgba(0,100,80,0.2)', name='Upper Bound')
    fig.add_scatter(x=df_forecast['ds'], y=df_forecast['yhat_lower'], fill='tonexty', mode='lines', line_color='rgba(0,100,80,0.2)', name='Lower Bound')
    st.plotly_chart(fig, use_container_width=True)

# To run the dashboard:
# streamlit run dashboard/app.py