#!/bin/bash

echo "Starting daily data pipeline..."

# Navigate to the project directory
# Make sure to update this path if needed
cd /path/to/your/mlops-retail-project/

# Activate your virtual environment if you have one
# source venv/bin/activate

# Step 1: Process new raw data
echo "Step 1: Processing raw data..."
python scripts/process_data.py

# Step 2: Generate all insights and models
echo "Step 2: Generating insights and forecasts..."
python scripts/generate_insights.py

echo "Daily pipeline completed."