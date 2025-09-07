# AI-Driven Cyber Defense System (Auto Intrusion Detection)
Real-time packet sniffing -> anomaly detection -> alert & auto-block

Stack: Python + Scapy + scikit-learn (IsolationForest) + Flask + Flask-SocketIO

## Contents
- app.py                 : Flask dashboard + REST endpoint to receive alerts
- sniffer.py             : Uses Scapy to sniff packets, extract features, call model and send alerts
- model.py               : Train / load an IsolationForest model (saves to models/isolation_forest.pkl)
- utils.py               : helper functions
- requirements.txt       : Python dependencies
- start.sh               : convenience script to setup & run (read before running)
- models/                : contains the saved model after running `python model.py`
- static/ and templates/ : minimal dashboard UI

## Important safety & permissions notes
- Packet sniffing usually requires root privileges. Run `sudo` for sniffer: `sudo python3 sniffer.py`.
- Auto-blocking uses `iptables` (Linux). Use with extreme caution. The blocker will run commands like:
  `sudo iptables -A INPUT -s <IP> -j DROP`
  You can disable auto-blocking by editing `sniffer.py` variable `AUTO_BLOCK = False`.
- This project is for defensive, educational use only. Do **not** use it to attack systems.

## Quick setup (Linux)
1. Create and activate a Python 3.8+ virtualenv:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Train or create the model:
   ```bash
   python3 model.py
   ```
   This creates `models/isolation_forest.pkl`.
4. Start the Flask dashboard:
   ```bash
   python3 app.py
   ```
   The dashboard runs on http://0.0.0.0:5000
5. In a new terminal (may require sudo), start the sniffer:
   ```bash
   sudo python3 sniffer.py
   ```
6. Generate test traffic (from another machine or using `hping3`, `curl` etc.) and watch alerts.

## Troubleshooting
- If scapy fails to import or sniff, ensure you have root and run:
  `sudo apt-get install python3-dev libpcap0.8-dev` (on Debian/Ubuntu)
- If you don't want auto-blocking, set `AUTO_BLOCK = False` in `sniffer.py`.
- The provided IsolationForest is trained on synthetic features for demo purposes. For production you must train it with real network traffic.

## Files included in this package
See project files.

Enjoy — and use responsibly.
