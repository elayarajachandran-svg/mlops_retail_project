import pandas as pd
import os
import joblib
import mlflow
import mlflow.prophet
from prophet import Prophet 
from prophet.diagnostics import cross_validation, performance_metrics

# Import your existing functions
from src.rfm import calculate_rfm, segment_customers
from src.analysis import get_store_performance, get_top_customers, analyze_payment_methods, simulate_campaign
from src.forecasting import train_sales_forecast_model # We will modify how we call this

def run_full_pipeline():
    """
    Executes the entire data analysis pipeline, now with MLflow tracking.
    """
    PROCESSED_DATA_PATH = os.path.join('data', 'processed', 'cleaned_data.csv')
    os.makedirs('artifacts', exist_ok=True)
    
    print("Loading processed data...")
    df = pd.read_csv(PROCESSED_DATA_PATH, parse_dates=['invoice_date'])

    # --- (RFM and other analyses remain the same) ---
    print("Performing RFM analysis...")
    rfm_data = calculate_rfm(df)
    rfm_segments = segment_customers(rfm_data)
    rfm_segments.to_csv('artifacts/rfm_segments.csv')
    print("RFM segments saved.")
    
    insights = {
        "store_performance": get_store_performance(df),
        "top_10_percent_customers": get_top_customers(df),
        "payment_method_distribution": analyze_payment_methods(df),
        "campaign_simulation_roi": simulate_campaign(rfm_segments)
    }
    joblib.dump(insights, 'artifacts/business_insights.pkl')
    print("Business insights saved.")

    # --- Sales Forecasting with MLflow Integration ---
    print("Training and generating sales forecast with MLflow tracking...")
    
    # Set up MLflow experiment
    mlflow.set_tracking_uri("sqlite:///mlflow.db") # Using a local SQLite DB for tracking
    mlflow.set_experiment("sales_forecasting")

    with mlflow.start_run() as run:
        # Prepare data for Prophet
        monthly_sales = df.resample('M', on='invoice_date')['total_price'].sum().reset_index()
        monthly_sales.columns = ['ds', 'y']
        
        # Train the model
        model = Prophet(yearly_seasonality=True, daily_seasonality=False)
        model.fit(monthly_sales)

        # Log parameters
        mlflow.log_param("seasonality_mode", model.seasonality_mode)
        mlflow.log_param("growth", model.growth)
        
        # Perform cross-validation to get metrics
        df_cv = cross_validation(model, initial='365 days', period='180 days', horizon='180 days')
        df_p = performance_metrics(df_cv)
        
        # Log metrics (e.g., Mean Absolute Percentage Error)
        mape = df_p['mape'].values[0]
        mlflow.log_metric("mape", mape)
        print(f"Logged MAPE to MLflow: {mape:.4f}")
        
        # Log the trained model
        mlflow.prophet.log_model(model, "prophet_sales_forecaster")
        print(f"Model logged to MLflow run: {run.info.run_id}")

        # Save the forecast artifact for the API
        future = model.make_future_dataframe(periods=12, freq='M')
        forecast_df = model.predict(future)
        forecast_df.to_csv('artifacts/sales_forecast.csv', index=False)
        print("Sales forecast artifact saved.")
    
    print("\nPipeline finished successfully!")

if __name__ == '__main__':
    run_full_pipeline()