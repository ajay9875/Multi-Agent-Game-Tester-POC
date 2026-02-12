#!/bin/bash

echo "Starting Backend Server..."
# Run FastAPI in the background (&)
uvicorn backend.main:app --reload --port 8000 &

echo "Waiting for Backend to initialize..."
sleep 5

echo "Starting Frontend UI..."
# Run Streamlit
streamlit run frontend/ui.py