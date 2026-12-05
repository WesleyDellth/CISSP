@echo off
cd /d "%~dp0"
if not exist .env (
  echo Missing .env file. Copy .env.example to .env and paste your MCP endpoint.
  pause
  exit /b 1
)
if not exist .venv (
  echo First run: setting up Python environment...
  python -m venv .venv || (echo Install Python 3.10+ from python.org first & pause & exit /b 1)
  .venv\Scripts\python -m pip install -r requirements.txt
)
.venv\Scripts\python bridge.py
pause
