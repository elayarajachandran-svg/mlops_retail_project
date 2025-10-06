import pandas as pd
from scipy.stats import ks_2samp, chi2_contingency

def detect_drift(reference_data, current_data):
    """
    Detects data drift using statistical tests.
    - Numerical columns: Kolmogorov-Smirnov test
    - Categorical columns: Chi-squared test
    Returns a DataFrame with drift results.
    """
    drift_results = []
    
    common_columns = reference_data.columns.intersection(current_data.columns)
    
    for col in common_columns:
        if col == 'invoice_date':  # Skip date column
            continue
        
        ref_col = reference_data[col].dropna()
        curr_col = current_data[col].dropna()
        
        if len(ref_col) == 0 or len(curr_col) == 0:
            continue
        
        if pd.api.types.is_numeric_dtype(ref_col):
            # KS test for numerical columns
            stat, p_value = ks_2samp(ref_col, curr_col)
            drift_score = 1 - p_value
            is_drifted = p_value < 0.05
        else:
            # Chi-squared test for categorical columns
            crosstab = pd.crosstab(ref_col, curr_col)
            if crosstab.shape[0] > 0 and crosstab.shape[1] > 0:
                chi2, p_value, dof, expected = chi2_contingency(crosstab)
                drift_score = 1 - p_value
                is_drifted = p_value < 0.05
            else:
                p_value = 1.0
                drift_score = 0.0
                is_drifted = False
        
        drift_results.append({
            'column': col,
            'p_value': round(p_value, 4),
            'drift_score': round(drift_score, 4),
            'drifted': is_drifted
        }) 
    
    return pd.DataFrame(drift_results)

def monitor_data_drift():
    """
    Simulates a monitoring job that checks for data drift using statistical tests.
    """
    print("Running data drift monitoring job...")

    try:
        reference_data = pd.read_csv('data/processed/cleaned_data.csv', parse_dates=['invoice_date'])
    except FileNotFoundError:
        print("Error: Reference data not found. Please run the data processing pipeline first.")
        return

    # Simulate new, incoming "current" data (e.g., the last month's worth of data)
    last_date = reference_data['invoice_date'].max()
    current_data = reference_data[reference_data['invoice_date'] > (last_date - pd.DateOffset(months=1))].copy()

    # --- Generate a Visual Report (for analysis) ---
    print("Generating data drift report...")
    drift_results = detect_drift(reference_data, current_data)
    report_path = 'reports/data_drift_report.html'
    drift_results.to_html(report_path, index=False)
    print(f"Visual drift report saved to {report_path}")

    # --- Run a Test Suite (for automation) ---
    print("Running data drift test suite for CI/CD validation...")
    all_passed = not drift_results['drifted'].any() if not drift_results.empty else True
    
    # Check the test suite result
    if all_passed:
        print("Data drift tests passed. No significant drift detected.")
    else:
        print("!!! Data drift tests FAILED. Significant drift detected. Retraining may be required. !!!")

    # Save the test suite results as well
    test_summary = pd.DataFrame({'all_passed': [all_passed]})
    test_suite_path = 'reports/data_drift_test_suite.html'
    test_summary.to_html(test_suite_path, index=False)
    print(f"Test suite report saved to {test_suite_path}")

if __name__ == '__main__':
    monitor_data_drift()