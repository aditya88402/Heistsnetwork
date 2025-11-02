#!/bin/bash

echo "=========================================="
echo "FoodExpress - Food Delivery Application"
echo "=========================================="
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

echo "Python version: $(python3 --version)"
echo ""

# Check if dependencies are installed
echo "Checking dependencies..."
python3 -c "import flask" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Flask not found. Installing dependencies..."
    python3 -m pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo ""
        echo "Error: Failed to install dependencies"
        echo "Please install manually:"
        echo "  python3 -m pip install -r requirements.txt"
        exit 1
    fi
else
    echo "✓ Dependencies are installed"
fi

echo ""
echo "Starting FoodExpress application..."
echo "Access the application at: http://localhost:5000"
echo "Driver dashboard at: http://localhost:5000/driver"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Run the application
python3 app.py
