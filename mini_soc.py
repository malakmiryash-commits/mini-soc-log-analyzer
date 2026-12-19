
import re
import ipaddress
from collections import Counter


# STEP 1: Read and clean log records
def load_logs(filename):

    try:
        with open(filename, "r") as file:
            logs = file.readlines()

        clean_logs = [log.strip() for log in logs if log.strip()]

        if not clean_logs:
            print("[WARNING] Log file is empty.")
            return None

        return clean_logs

    except FileNotFoundError:
        print("[ERROR] Log file not found.")
        return None


# STEP 2: Analyze failed login attempts
def analyze_logs(logs):

    failed_logs = []
    failed_ips = []

    for log in logs:

        if "LOGIN FAILED" in log:
            failed_logs.append(log)

            # Extract IP address
            match = re.search(r"\d+\.\d+\.\d+\.\d+", log)

            if match:
                ip = match.group()

                try:
                    ipaddress.ip_address(ip)
                    failed_ips.append(ip)

                except ValueError:
                    print("[WARNING] Invalid IP address:", ip)

    return failed_logs, failed_ips


# STEP 3: Generate security report
def generate_report(logs, failed_logs, failed_ips):

    counts = Counter(failed_ips)

    print("\n========== SECURITY REPORT ==========")

    print("Total log records:", len(logs))
    print("Failed login attempts:", len(failed_logs))
    print("Unique IPs with failed logins:", len(counts))

    print("\nFailed login count per IP:")

    if counts:
        for ip, count in counts.items():
            print(ip, ":", count)
    else:
        print("No failed login IPs found.")

    print("\nRepeated failure sources:")

    suspicious_found = False

    for ip, count in counts.items():

        if count >= 2:
            print(f"[WARNING] {ip} - {count} failed attempts")
            suspicious_found = True

    if not suspicious_found:
        print("No repeated failure sources detected.")

    print("=====================================")


# STEP 4: Main program
def main():

    logs = load_logs("auth.log")

    if logs is None:
        return

    failed_logs, failed_ips = analyze_logs(logs)

    generate_report(logs, failed_logs, failed_ips)


# STEP 5: Program execution
if __name__ == "__main__":
    main()

