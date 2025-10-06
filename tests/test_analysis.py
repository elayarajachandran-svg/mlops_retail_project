import pandas as pd
from src.analysis import analyze_payment_methods

def test_analyze_payment_methods():
    """
    A simple test to check the payment method analysis function.
    """
    data = {'payment_method': ['Credit Card', 'Cash', 'Credit Card', 'Debit Card']}
    df = pd.DataFrame(data)
    
    result = analyze_payment_methods(df)
    
    assert 'Credit Card' in result
    assert result['Credit Card'] == 50.0
    assert result['Cash'] == 25.0