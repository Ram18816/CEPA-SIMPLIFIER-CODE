#!/bin/sh
cd "$(dirname "$0")"
# First run sets up a private Python folder (.venv). If setup did not finish, it is tried again.
if [ ! -f .venv/ready.txt ]; then
  echo "First run: setting up, this takes 1 to 2 minutes..."
  [ -x .venv/bin/python ] || python3 -m venv .venv || { echo "Python 3.10 or newer is required: https://www.python.org/downloads/"; exit 1; }
  .venv/bin/python -m pip install -q -r requirements.txt && echo ok > .venv/ready.txt \
    || { echo "Setup could not download the packages. Check the internet connection and run this file again."; exit 1; }
fi
.venv/bin/python app.py
