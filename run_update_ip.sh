#!/bin/bash
# Script to run update_ip.py in the virtual environment

cd "$(dirname "$0")" || exit 1

# Activate virtual environment
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run: python3 -m venv venv"
    exit 1
fi

source venv/bin/activate

# Check if requests is installed
python -c "import requests" 2>/dev/null || {
    echo "❌ requests not installed. Installing..."
    pip install requests
}

# Run the script
echo "🚀 Starting GoDaddy DDNS updater (using virtual environment)..."
echo "Press Ctrl+C to stop"
echo ""
python update_ip.py



