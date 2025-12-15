#!/bin/bash
# Script to start the FastAPI server on 0.0.0.0:8000
# Keeps server running even if terminal closes

cd "$(dirname "$0")" || exit 1

# Activate virtual environment
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run: python3 -m venv venv"
    exit 1
fi

source venv/bin/activate

# Check if server is already running
if lsof -ti:80 > /dev/null 2>&1; then
    echo "⚠️  Server is already running on port 80"
    echo "   PID: $(lsof -ti:80)"
    echo "   To stop it: kill $(lsof -ti:80)"
    exit 1
fi

echo "🚀 Starting SBTech Backend Server..."
echo "   Host: 0.0.0.0"
echo "   Port: 80"
echo "   API Docs: http://localhost/docs"
echo ""
echo "⚠️  Note: Port 80 requires root privileges (sudo password will be requested)"
echo ""

# Start server with nohup to keep it running (requires sudo for port 80)
# Using -E to preserve environment variables (like PATH for venv)
sudo -E nohup uvicorn app.main:app --host 0.0.0.0 --port 80 > server.log 2>&1 &
SERVER_PID=$!

# Wait a moment to check if it started
sleep 2

if ps -p $SERVER_PID > /dev/null; then
    echo "✅ Server started successfully!"
    echo "   PID: $SERVER_PID"
    echo "   Logs: server.log"
    echo "   To stop: kill $SERVER_PID"
    echo ""
    echo "Server is running in the background."
    echo "To view logs: tail -f server.log"
else
    echo "❌ Server failed to start. Check server.log for errors."
    exit 1
fi

