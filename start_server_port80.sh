#!/bin/bash
# Start server on port 80 (requires sudo)
cd "$(dirname "$0")" || exit 1

source venv/bin/activate

if lsof -ti:80 > /dev/null 2>&1; then
    echo "⚠️  Port 80 is already in use"
    exit 1
fi

echo "Starting server on port 80 (requires sudo)..."
sudo -E uvicorn app.main:app --host 0.0.0.0 --port 80
