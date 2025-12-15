#!/bin/bash
# Script to stop the FastAPI server

cd "$(dirname "$0")" || exit 1

PID=$(lsof -ti:80 2>/dev/null)

if [ -z "$PID" ]; then
    echo "ℹ️  No server running on port 80"
    exit 0
fi

echo "🛑 Stopping server (PID: $PID)..."
sudo kill $PID

# Wait a moment and check
sleep 1

if lsof -ti:80 > /dev/null 2>&1; then
    echo "⚠️  Server still running, forcing stop..."
    sudo kill -9 $PID
    sleep 1
fi

if lsof -ti:80 > /dev/null 2>&1; then
    echo "❌ Failed to stop server"
    exit 1
else
    echo "✅ Server stopped successfully"
fi

