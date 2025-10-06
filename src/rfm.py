import pandas as pd

def calculate_rfm(df):
    """
    Calculates Recency, Frequency, and Monetary scores for each customer.
    """
    # Set the snapshot date for recency calculation (one day after the last transaction)
    snapshot_date = df['invoice_date'].max() + pd.Timedelta(days=1)
    
    # Calculate RFM metrics
    rfm_data = df.groupby('customer_id').agg({
        'invoice_date': lambda date: (snapshot_date - date.max()).days,
        'invoice_no': 'count',
        'total_price': 'sum'
    }).rename(columns={
        'invoice_date': 'recency',
        'invoice_no': 'frequency',
        'total_price': 'monetary'
    })
    
    return rfm_data

def segment_customers(rfm_data):
    """
    Segments customers based on RFM scores using quantiles.
    """
    # Create labels and assign scores
    r_labels = range(4, 0, -1)  # Higher recency (lower days) is better
    f_labels = range(1, 5)
    m_labels = range(1, 5)

    rfm_data['r_score'] = pd.qcut(rfm_data['recency'], q=4, labels=r_labels, duplicates='drop').astype(int)
    # This new line handles duplicates by ranking them first
    rfm_data['f_score'] = pd.qcut(rfm_data['frequency'].rank(method='first'), q=4, labels=f_labels).astype(int)
    rfm_data['m_score'] = pd.qcut(rfm_data['monetary'], q=4, labels=m_labels, duplicates='drop').astype(int)

    # Combine scores to get RFM score and segment
    rfm_data['rfm_score'] = rfm_data[['r_score', 'f_score', 'm_score']].sum(axis=1)

    # Define segments based on the combined score
    def assign_segment(score):
        if score >= 11:
            return 'Champions' # Best customers
        elif score >= 9:
            return 'Loyal Customers'
        elif score >= 6:
            return 'Potential Loyalists'
        elif score >= 4:
            return 'At-Risk Customers'
        else:
            return 'Lost'

    rfm_data['segment'] = rfm_data['rfm_score'].apply(assign_segment)
    
    return rfm_data