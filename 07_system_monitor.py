import os
import platform
from datetime import datetime

try:
    import psutil
except ImportError:
    psutil = None


def get_memory_usage():
    if psutil:
        memory = psutil.virtual_memory()
        return memory.total / (1024 ** 3), memory.percent

    if platform.system() == "Windows":
        import ctypes

        class MemoryStatus(ctypes.Structure):
            _fields_ = [
                ("length", ctypes.c_ulong),
                ("memory_load", ctypes.c_ulong),
                ("total_phys", ctypes.c_ulonglong),
                ("avail_phys", ctypes.c_ulonglong),
                ("total_page_file", ctypes.c_ulonglong),
                ("avail_page_file", ctypes.c_ulonglong),
                ("total_virtual", ctypes.c_ulonglong),
                ("avail_virtual", ctypes.c_ulonglong),
                ("avail_extended_virtual", ctypes.c_ulonglong),
            ]

        status = MemoryStatus()
        status.length = ctypes.sizeof(status)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
            return status.total_phys / (1024 ** 3), status.memory_load

    return 0.0, 0.0


def get_disk_usage():
    if psutil:
        return psutil.disk_usage(os.path.abspath(os.sep)).percent

    if platform.system() == "Windows":
        import ctypes

        drive = os.path.abspath(os.sep)
        free_bytes = ctypes.c_ulonglong(0)
        total_bytes = ctypes.c_ulonglong(0)
        if ctypes.windll.kernel32.GetDiskFreeSpaceExW(
            drive,
            None,
            ctypes.byref(total_bytes),
            ctypes.byref(free_bytes),
        ):
            used = total_bytes.value - free_bytes.value
            return round(used * 100 / total_bytes.value, 2) if total_bytes.value else 0.0

    try:
        usage = os.statvfs(os.path.abspath(os.sep))
        total = usage.f_blocks * usage.f_frsize
        available = usage.f_bavail * usage.f_frsize
        return round((total - available) * 100 / total, 2) if total else 0.0
    except (AttributeError, OSError):
        return 0.0


def get_system_info():
    print("\n====== SYSTEM DIAGNOSTICS ======")

    info = {
        "Computer": platform.node(),
        "Operating System": platform.system(),
        "OS Version": platform.version(),
        "Processor": platform.processor(),
        "CPU Cores": psutil.cpu_count(),
        "RAM Total (GB)": round(psutil.virtual_memory().total / (1024 ** 3), 2),
        "RAM Usage (%)": psutil.virtual_memory().percent,
        "Disk Usage (%)": psutil.disk_usage(os.path.abspath(os.sep)).percent,
    }

    for key, value in info.items():
        print(f"{key}: {value}")

    return info


def save_report(info):
    filename = "system_report.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("====== SYSTEM DIAGNOSTICS REPORT ======\n")
        file.write("=====================================\n")
        file.write(f"Date: {datetime.now()}\n\n")

        for key, value in info.items():
            file.write(f"{key}: {value}\n")

    print("\nReport saved:", filename)


def main():
    system_info = get_system_info()
    save_report(system_info)
    print("\nDiagnostics completed successfully!")


if __name__ == "__main__":
    main()

