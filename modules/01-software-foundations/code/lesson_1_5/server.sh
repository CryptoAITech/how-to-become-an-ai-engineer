#!/usr/bin/env bash
# helper for the recorded demo: ./server.sh start|stop
pat="[u]vicorn app.main:app --port 8000"
if [ "$1" = start ]; then
  pkill -f "$pat"; sleep 0.3
  nohup uvicorn app.main:app --port 8000 > /tmp/uv8000.log 2>&1 &
  sleep 2.5
else
  pkill -f "$pat"; sleep 0.3
fi
