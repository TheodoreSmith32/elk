import json
import random
import time
from datetime import datetime

# Konfigurasi
LOG_FILE = "logs/mbanking_activity.log"
LEVELS = ["INFO", "WARN", "ERROR"]

def generate_log():
    activities = [
        {"action": "LOGIN", "weight": [0.7, 0.2, 0.1]}, # Probabilitas INFO, WARN, ERROR
        {"action": "TRANSACTION", "weight": [0.8, 0.1, 0.1]},
        {"action": "BALANCE_INQUIRY", "weight": [0.9, 0.05, 0.05]},
        {"action": "INTERBANK_TRANSFER", "weight": [0.75, 0.15, 0.1]},
        {"action": "BIOMETRIC_UPDATE", "weight": [0.85, 0.1, 0.05]}
    ]

    selected_act = random.choice(activities)
    level = random.choices(LEVELS, weights=selected_act["weight"])[0]
    
    # Logic untuk pesan error/warn
    status_msg = "Success"
    if level == "WARN":
        status_msg = "Slow response from server" if selected_act["action"] != "LOGIN" else "Invalid Password (1/3)"
    elif level == "ERROR":
        status_msg = "Connection Timeout" if selected_act["action"] != "TRANSACTION" else "Insufficient Balance"

    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "level": level,
        "app_name": "M-Banking-Core",
        "user_details": {
            "user_id": f"USR_{random.randint(1000, 9999)}",
            "device": {
                "os": random.choice(["Android 13", "iOS 17.2"]),
                "ip_address": f"192.168.{random.randint(1, 255)}.{random.randint(1, 255)}"
            }
        },
        "activity": {
            "action": selected_act["action"],
            "status": status_msg,
            "metadata": {
                "session_id": f"SESS-{random.getrandbits(32)}",
                "amount": random.randint(10000, 5000000) if "TRANSFER" in selected_act["action"] or "TRANSACTION" in selected_act["action"] else 0,
                "currency": "IDR"
            }
        }
    }

    return log_entry

print(f"Memulai generate log ke {LOG_FILE}... (Ctrl+C untuk berhenti)")

try:
    with open(LOG_FILE, "a") as f:
        while True:
            log_data = generate_log()
            # Menulis format: LEVEL | JSON
            f.write(json.dumps(log_data) + "\n")
            f.flush()
            
            # Print di console untuk monitoring
            print(f"[{log_data['level']}] {log_data['activity']['action']} - {log_data['activity']['status']}")
            
            time.sleep(random.uniform(0.5, 2.0)) # Jeda acak biar natural
except KeyboardInterrupt:
    print("\nLog generation dihentikan.")