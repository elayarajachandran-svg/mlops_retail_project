from fastapi import FastAPI, HTTPException
import pandas as pd
import joblib
import os

# Initialize FastAPI app
app = FastAPI(
    title="Retail Store & Customer Insights API",
    description="An API to serve insights on store performance, customer behavior, and sales trends.",
    version="1.0.0"
)

# --- Load Artifacts at Startup ---
# This is efficient as files are loaded once when the app starts.
try:
    rfm_segments = pd.read_csv('artifacts/rfm_segments.csv').set_index('customer_id')
    sales_forecast = pd.read_csv('artifacts/sales_forecast.csv')
    business_insights = joblib.load('artifacts/business_insights.pkl')
except FileNotFoundError:
    raise RuntimeError("Artifacts not found. Please run 'scripts/generate_insights.py' first.")

# --- API Endpoints ---

@app.get("/")
def read_root():
    return {"message": "Welcome to the Retail Insights API. Navigate to /docs for details."}

@app.get("/kpi/store-performance")
def get_store_performance():
    """Returns total revenue and transaction count for each store."""
    return business_insights["store_performance"]

@app.get("/kpi/payment-methods")
def get_payment_distribution():
    """Returns the percentage distribution of payment methods."""
    return business_insights["payment_method_distribution"]
    
@app.get("/customers/top-spenders")
def get_top_spenders():
    """Returns the top 10% of customers by total spending."""
    return business_insights["top_10_percent_customers"]

@app.get("/customers/segment/{customer_id}")
def get_customer_segment(customer_id: str):
    """
    Returns the RFM segment for a given customer ID.
    Example: C241288
    """
    if customer_id not in rfm_segments.index:
        raise HTTPException(status_code=404, detail="Customer ID not found.")
    
    segment_info = rfm_segments.loc[customer_id]
    return {"customer_id": customer_id, "segment": segment_info['segment']}

@app.get("/trends/sales-forecast")
def get_sales_forecast():
    """Returns the monthly sales forecast for the next 12 months."""
    # Convert 'ds' to string for JSON compatibility
    forecast_json = sales_forecast.copy()
    forecast_json['ds'] = forecast_json['ds'].astype(str)
    return forecast_json.to_dict('records')

@app.get("/simulation/campaign-roi")
def get_campaign_roi():
    """
    Returns the projected ROI for a discount campaign targeting high-value customers.
    """
    return business_insights["campaign_simulation_roi"]

# To run the app:
# uvicorn api.main:app --reload