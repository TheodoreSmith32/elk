import logging
import json
from datetime import datetime

logging.basicConfig(
    filename="logs/login_activity.log",
    level=logging.INFO
)

def log_login(username, ip, status):

    log_data = {
        "timestamp": datetime.now().isoformat(),
        "username": username,
        "ip": ip,
        "status": status,
        "channel": "mobile_banking"
    }

    logging.info(json.dumps(log_data))


log_login("jun", "192.168.1.10", "SUCCESS")
log_login("jun", "192.168.1.10", "FAILED")