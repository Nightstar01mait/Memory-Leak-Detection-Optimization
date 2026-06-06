import psutil
import os
import time
from datetime import datetime

from app.cleanup.memory_cleanup import cleanup_memory

# Create logs directory automatically
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")

os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "memory.log")

process = psutil.Process(os.getpid())

def get_memory_usage():
    memory_info = process.memory_info()

    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "rss_memory_mb": round(memory_info.rss / 1024 / 1024, 2),
        "vms_memory_mb": round(memory_info.vms / 1024 / 1024, 2),
        "cpu_percent": process.cpu_percent(interval=1)
    }

def monitor_memory():
    while True:
        usage = get_memory_usage()

        print("Memory Usage:", usage)

        with open(LOG_FILE, "a") as log_file:
            log_file.write(f"{usage}\n")

        #Trigger cleanup if needed
        cleanup_memory(usage["rss_memory_mb"])

        time.sleep(10)