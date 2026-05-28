import psutil
import time

CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 80

print("System Monitor Started...\n")

while True:
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    processes = len(psutil.pids())

    print("\n------ SYSTEM STATUS ------")
    print(f"CPU Usage: {cpu}%")
    print(f"Memory Usage: {memory}%")
    print(f"Disk Usage: {disk}%")
    print(f"Running Processes: {processes}")

    if cpu > CPU_THRESHOLD:
        print("⚠ ALERT: High CPU usage!")

    if memory > MEMORY_THRESHOLD:
        print("⚠ ALERT: High Memory usage!")

    if disk > DISK_THRESHOLD:
        print("⚠ ALERT: High Disk usage!")

    print("---------------------------")

    time.sleep(5)