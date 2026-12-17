
import platform
import socket
import os
import shutil


def get_system_info():
    try:
        cpu_count = os.cpu_count() or 1
    except OSError:
        cpu_count = 1

    try:
        total_memory = None
        with open("/proc/meminfo", "r", encoding="utf-8") as file:
            for line in file:
                if line.startswith("MemTotal:"):
                    total_memory = int(line.split()[1]) * 1024
                    break
    except (OSError, ValueError):
        total_memory = None

    disk = shutil.disk_usage("/")

    return {
        "hostname": socket.gethostname(),
        "operating_system": platform.system(),
        "os_version": platform.release(),
        "python_version": platform.python_version(),
        "architecture": platform.machine(),
        "processor": platform.processor() or "Unknown",
        "cpu_count": cpu_count,
        "total_memory_bytes": total_memory,
        "disk_total_bytes": disk.total,
        "disk_free_bytes": disk.free
    }
