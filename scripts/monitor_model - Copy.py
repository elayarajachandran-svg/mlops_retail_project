import pandas as pd
from evidently.report import Report
from evidently.metrics import DataDriftTable
from evidently.test_suite import TestSuite
from evidently.test_presets import DataDrift as DataDriftTest

def monitor_data_drift():
    """
    Simulates a monitoring job that checks for data drift using the updated Evidently AI API.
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
    data_drift_report = Report(metrics=[DataDriftTable()])
    data_drift_report.run(reference_data=reference_data, current_data=current_data)
    report_path = 'reports/data_drift_report.html'
    data_drift_report.save_html(report_path)
    print(f"Visual drift report saved to {report_path}")

    # --- Run a Test Suite (for automation) ---
    print("Running data drift test suite for CI/CD validation...")
    data_drift_test_suite = TestSuite(tests=[DataDriftTest()])
    data_drift_test_suite.run(reference_data=reference_data, current_data=current_data)
    
    # Check the test suite result
    if data_drift_test_suite.as_dict()['summary']['all_passed']:
        print("Data drift tests passed. No significant drift detected.")
    else:
        print("!!! Data drift tests FAILED. Significant drift detected. Retraining may be required. !!!")

    # Save the test suite results as well
    test_suite_path = 'reports/data_drift_test_suite.html'
    data_drift_test_suite.save_html(test_suite_path)
    print(f"Test suite report saved to {test_suite_path}")

if __name__ == '__main__':
    monitor_data_drift()
