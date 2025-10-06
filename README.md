# MLOps Capstone Project: Retail Store & Customer Insights

This project is an end-to-end analytics and MLOps pipeline designed to derive actionable insights from retail sales data. It processes daily sales, segments customers using RFM analysis, analyzes performance metrics, and deploys these insights via a web API and an interactive dashboard.

---

## 🎯 Project Goal

The primary goal is to surface actionable insights—such as top-performing stores, most loyal customers, and seasonal sales patterns—to help business stakeholders make data-driven decisions regarding marketing campaigns and inventory strategy.

---

## ✨ Key Features

-   **Automated Data Processing**: Cleans, transforms, and prepares raw sales data.
-   **RFM Customer Segmentation**: Segments customers into actionable categories like 'Champions', 'At-Risk', and 'Lost'.
-   **Performance Analytics**: Computes KPIs for store-level revenue and transaction volumes.
-   **Sales Forecasting**: Predicts future sales trends using a time-series model.
-   **API for Insights**: Serves all analytical results via a robust FastAPI application.
-   **Interactive Dashboard**: Provides a user-friendly interface for stakeholders to explore the data.
-   **CI/CD Ready**: Includes a Dockerfile for containerization and a GitHub Actions workflow for automated testing.

---

## 📂 Project Structure

mlops-retail-project/
│
├── api/main.py                 # FastAPI application
├── artifacts/                  # Stores generated models and data files
├── data/
│   ├── raw/customer_shopping_data.csv
│   └── processed/cleaned_data.csv
├── dashboard/app.py            # Streamlit dashboard
├── scripts/
│   ├── process_data.py         # Cleans and prepares raw data
│   └── generate_insights.py    # Runs analyses and creates artifacts
├── src/                        # Source code for analysis and modeling
├── .gitignore
├── Dockerfile                  # Containerization instructions
├── README.md                   # This file
└── requirements.txt            # Python dependencies




---

## 🚀 Setup and Execution Guide

Follow these steps precisely to set up and run the project on your local machine.

### ### Step 1: Initial Setup

1.  **Prerequisites**: Make sure you have Python 3.9+ installed on your system.
2.  **Create Project Folder**: Create your main project folder and navigate into it.
3.  **Add the Dataset**: Place your `customer_shopping_data.csv` file inside the `data/raw/` directory.
4.  **Create Virtual Environment**: Open your terminal in the project root folder and create a virtual environment. This keeps your project dependencies isolated.
    ```bash
    python -m venv .venv
    ```
5.  **Activate Virtual Environment**:
    -   On **Windows**:
        ```powershell
        .venv\Scripts\activate
        ```
    -   On **macOS/Linux**:
        ```bash
        source .venv/bin/activate
        ```
    You will see `(.venv)` at the beginning of your terminal prompt.

6.  **Install Dependencies**: Install all required libraries from the `requirements.txt` file.
    ```bash
    pip install -r requirements.txt
    ```

### ### Step 2: Run the Data Pipeline ⚙️

This stage processes the raw data and generates the analytical files (artifacts) needed by the API.

1.  **Process the Raw Data**: This script reads the raw CSV and creates `cleaned_data.csv`.
    ```bash
    python -m scripts.process_data
    ```
2.  **Generate Insights**: This script reads the cleaned data and creates all the analysis files (RFM segments, forecasts, etc.) in the `artifacts/` folder.
    ```bash
    python -m scripts.generate_insights
    ```
    After this, you should see a "Pipeline finished successfully!" message.

### ### Step 3: Start the API Server 🚀

Now, you will launch the API server to serve the insights you just generated.

1.  **Run the Uvicorn Server**: In the same terminal, execute the following command:
    ```bash
    uvicorn api.main:app --reload
    ```
2.  **Check the Output**: The server is running when you see a line like:
    `INFO:     Uvicorn running on http://1227.0.0.1:8000 (Press CTRL+C to quit)`

    ❗ **Important**: **Leave this terminal running!** Do not close it. The API server must be active for the dashboard to work.

### ### Step 4: Launch the Dashboard 📊

This is the final step where you will visualize your results. This **must be done in a new terminal**.

1.  **Open a NEW Terminal**: In VS Code, click the `+` icon in the terminal panel. On other systems, just open a new, separate terminal window.
2.  **Navigate to Project Folder**: Make sure your new terminal is also in the `mlops-retail-project` root folder.
3.  **Activate the Environment**: You must activate the virtual environment again in this new terminal.
    -   On **Windows**:
        ```powershell
        .venv\Scripts\activate
        ```
    -   On **macOS/Linux**:
        ```bash
        source .venv/bin/activate
        ```
4.  **Run the Streamlit App**:
    ```bash
    streamlit run dashboard/app.py
    ```
A new tab will automatically open in your web browser with the interactive dashboard. You will now have **two active terminals**: one for the API server and one for the Streamlit dashboard.