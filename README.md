# Mini SOC Log Analyzer

A beginner cybersecurity automation project built using Python.

## Overview

Mini SOC Log Analyzer reads authentication log files and identifies failed login attempts, extracts and validates IPv4 addresses, counts authentication failures per IP, and flags repeated failures.

## Features

- Reads authentication logs from a file.
- Handles missing and empty log files.
- Detects failed login attempts.
- Extracts IPv4 addresses using regular expressions.
- Validates IP addresses using Python's `ipaddress` module.
- Counts failed attempts using `Counter`.
- Flags IP addresses with two or more failed attempts.
- Generates a readable security report.

## Technologies Used

- Python 3
- Regular Expressions (`re`)
- `collections.Counter`
- `ipaddress`
- File Handling
- Exception Handling

## Project Structure

```text
mini-soc-log-analyzer/
├── mini_soc.py
├── auth.log
├── README.md
└── .gitignore
```

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/mini-soc-log-analyzer.git
```

Navigate into the project:

```bash
cd mini-soc-log-analyzer
```

Run the analyzer:

```bash
python3 mini_soc.py
```

## Detection Logic

The project uses a configurable threshold of two or more failed login attempts from the same IP address to flag repeated failures.

These alerts are indicators for further investigation, not proof of malicious activity.

## Testing

Tested against:

1. Normal authentication logs.
2. No failed login attempts.
3. Repeated failures from one IP.
4. Invalid IP addresses.
5. Missing log files.
6. Empty log files.

## Learning Outcomes

This project helped me practice Python fundamentals in a cybersecurity context, including file handling, regex, IP validation, exception handling, data structures, and basic security log analysis.

## Disclaimer

This is an educational project using synthetic log data. It is not a production-grade SIEM or intrusion detection system.
