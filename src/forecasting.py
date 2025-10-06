import pandas as pd
from prophet import Prophet

def train_sales_forecast_model(df):
    """
    Trains a Prophet model to forecast monthly sales.
    """
    # Aggregate data to monthly sales
    df['invoice_date'] = pd.to_datetime(df['invoice_date'])
    monthly_sales = df.resample('M', on='invoice_date')['total_price'].sum().reset_index()
    monthly_sales.columns = ['ds', 'y'] # Prophet requires columns 'ds' and 'y'
    
    # Initialize and fit the model
    model = Prophet(yearly_seasonality=True, daily_seasonality=False)
    model.fit(monthly_sales)
    
    return model

def predict_future_sales(model, periods=12):
    """
    Uses a trained model to predict future sales.
    """
    # Create a future dataframe for predictions
    future = model.make_future_dataframe(periods=periods, freq='M')
    forecast = model.predict(future)
    
    # Return the forecast with key columns
    return forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']]