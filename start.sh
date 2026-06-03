#!/bin/bash
set -e

echo "=== Brand2Blog ==="

# Backend
echo "[1/2] Starting FastAPI backend..."
cd backend
if [ -d "venv" ]; then source venv/bin/activate; fi
if [ -f ".env" ]; then export $(grep -v '^#' .env | xargs); fi
python app/main.py &
BACKEND_PID=$!
echo "    Backend PID: $BACKEND_PID"

# Wait for backend
echo "    Waiting for backend..."
for i in $(seq 1 15); do
    if curl -s http://localhost:8000/api/health > /dev/null 2>&1; then
        echo "    Backend ready."
        break
    fi
    sleep 1
done

# Frontend
echo "[2/2] Starting Streamlit frontend..."
cd ../frontend
if [ -d "venv" ]; then source venv/bin/activate; fi
streamlit run app.py --server.port 8501

# Cleanup on exit
kill $BACKEND_PID 2>/dev/null
