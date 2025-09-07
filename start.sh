#!/bin/bash
# Convenience script to set up virtualenv, install deps, train model and run app.
set -e
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
python3 model.py
echo "Run 'python3 app.py' in one terminal, and 'sudo python3 sniffer.py' in another (if you want sniffing)."
