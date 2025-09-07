# sniffer.py
# Run this as root (sudo) to capture packets on an interface.
# Detect anomalies → block attacker IP → send email alert → update dashboard.

import time
import requests
import subprocess
import smtplib
from email.mime.text import MIMEText
from scapy.all import sniff, IP
from utils import packet_to_features, load_model

# ====== CONFIG ======
SENDER_EMAIL = "unofficialyug04@gmail.com"
SENDER_PASSWORD = "atjh vfnl axlk yzlw"  # App Password
RECEIVER_EMAIL = "patilyug444@gmail.com"
DASHBOARD_URL = "http://127.0.0.1:5000/alert"

# Load AI model
MODEL = load_model()

# ====== AUTO BLOCK FUNCTION ======
def block_ip(ip):
    try:
        subprocess.run(
            ["sudo", "iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"],
            check=True
        )
        print(f"[!] Blocked IP: {ip}")
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Failed to block {ip}: {e}")

# ====== EMAIL ALERT FUNCTION ======
def send_email_alert(ip, score):
    try:
        subject = f"🚨 AI Cyber Defense Alert: Suspicious IP {ip}"
        body = f"""
        Anomaly detected by AI Cyber Defense System.

        Source IP: {ip}
        Detection Score: {score}

        Action Taken: IP has been BLOCKED automatically.
        Time: {time.strftime('%Y-%m-%d %H:%M:%S')}
        """

        msg = MIMEText(body)
        msg['Subject'] = subject
        msg['From'] = SENDER_EMAIL
        msg['To'] = RECEIVER_EMAIL

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())

        print(f"[EMAIL] Alert sent to {RECEIVER_EMAIL}")
    except Exception as e:
        print(f"[ERROR] Failed to send email: {e}")

# ====== PACKET HANDLER ======
def process_packet(packet):
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        features = packet_to_features(packet)
        prediction = MODEL.predict([features])[0]
        score = MODEL.decision_function([features])[0]

        if prediction == -1:  # anomaly detected
            print(f"Anomaly detected — src={src_ip} dst={dst_ip} score={score}")
            block_ip(src_ip)
            send_email_alert(src_ip, score)

            # also send to Flask dashboard
            alert_data = {
                "src_ip": src_ip,
                "dst_ip": dst_ip,
                "score": float(score),
                "prediction": int(prediction),
                "blocked": True,
                "time": time.strftime('%Y-%m-%d %H:%M:%S')
            }
            try:
                requests.post(DASHBOARD_URL, json=alert_data, timeout=2)
                print("[DASHBOARD] Alert sent to Flask")
            except Exception as e:
                print(f"[ERROR] Failed to send alert to Flask: {e}")

# ====== MAIN ======
if __name__ == "__main__":
    import sys
    iface = sys.argv[1] if len(sys.argv) > 1 else None
    print(f"Starting sniffing... Interface={iface} count=0")
    sniff(iface=iface, prn=process_packet, store=False)
