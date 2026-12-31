@echo off
title India-Oman CEPA Tariff Assistant
cd /d "%~dp0"
rem First run sets up a private Python folder (.venv). If setup did not finish, it is tried again.
if not exist .venv\ready.txt (
  echo First run: setting up, this takes 1 to 2 minutes...
  if not exist .venv python -m venv .venv
  if not exist .venv\Scripts\python.exe (
    echo Python 3.10 or newer is required: https://www.python.org/downloads/
    pause
    exit /b
  )
  .venv\Scripts\python -m pip install --quiet -r requirements.txt && echo ok> .venv\ready.txt
  if not exist .venv\ready.txt (
    echo Setup could not download the packages. Check the internet connection and run this file again.
    pause
    exit /b
  )
)
.venv\Scripts\python app.py
pause
