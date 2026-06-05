# DevSecOps Log Monitor

A lightweight Python-based log monitoring tool designed for security automation. It watches a directory for log file changes and sends real-time alerts to Telegram when specific security-related patterns (like "failed password", "sudo", or "error") are detected.

## Features
- Real-time directory watching using `watchdog`.
- Pattern-based filtering for security events.
- Instant Telegram notifications.
- YAML-based configuration.

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Configure your bot token and chat ID in `config.yaml`.
3. Run the monitor:
   ```bash
   python monitor.py
   ```

## Why this project?
In my previous role, I realized that manual log checking was a bottleneck. I built this tool to automate incident detection, allowing the security team to respond to potential threats within seconds rather than hours.
