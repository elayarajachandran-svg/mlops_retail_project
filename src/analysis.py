import pandas as pd

def get_store_performance(df):
    """Analyzes sales volume and revenue across stores."""
    performance = df.groupby('shopping_mall').agg(
        total_revenue=('total_price', 'sum'),
        total_transactions=('invoice_no', 'nunique')
    ).sort_values(by='total_revenue', ascending=False)
    return performance.to_dict('index')

def get_top_customers(df, top_n_percent=0.10):
    """Identifies top N% customers by purchase value."""
    customer_spend = df.groupby('customer_id')['total_price'].sum().sort_values(ascending=False)
    top_n_customers = int(len(customer_spend) * top_n_percent)
    return customer_spend.head(top_n_customers).to_dict()

def analyze_payment_methods(df):
    """Analyzes the distribution of payment methods."""
    payment_dist = df['payment_method'].value_counts(normalize=True) * 100
    return payment_dist.to_dict()

def get_category_insights(df):
    """Finds profitable categories and their customer segments."""
    category_profit = df.groupby('category')['total_price'].sum().sort_values(ascending=False)
    return category_profit.to_dict()

def simulate_campaign(rfm_df, avg_conversion_rate=0.05, avg_order_value=500):
    """
    Simulates a campaign targeting high-value customers (Champions).
    Projects ROI for a 10% discount campaign.
    """
    high_value_customers = rfm_df[rfm_df['segment'] == 'Champions']
    num_targeted = len(high_value_customers)
    
    # Projected responders
    projected_responders = int(num_targeted * avg_conversion_rate)
    
    # Revenue from campaign (before discount)
    gross_revenue = projected_responders * avg_order_value
    
    # Cost of discount
    discount_cost = gross_revenue * 0.10
    
    # Net revenue from campaign
    net_revenue = gross_revenue - discount_cost
    
    # Assuming campaign admin cost is negligible for this simulation
    roi = (net_revenue - discount_cost) / discount_cost
    
    return {
        "targeted_customers": num_targeted,
        "projected_responders": projected_responders,
        "projected_gross_revenue": gross_revenue,
        "total_discount_cost": discount_cost,
        "projected_net_revenue": net_revenue,
        "projected_roi": f"{roi:.2%}"
    }