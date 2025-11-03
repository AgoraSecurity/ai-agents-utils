#!/usr/bin/env python3
"""
Slack Notification Script

Reads environment variables and sends messages to Slack via webhook.
Usage: python slack_notify.py --message "Your message here"
"""

import argparse
import os
import sys
from pathlib import Path

import requests


def load_env_file(env_path=".env"):
    """Load environment variables from .env file."""
    env_file = Path(env_path)
    if not env_file.exists():
        print(f"Warning: {env_path} file not found")
        return
    
    with open(env_file, 'r') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):
                if '=' in line:
                    key, value = line.split('=', 1)
                    # Remove quotes if present
                    value = value.strip('"\'')
                    os.environ[key.strip()] = value


def send_slack_message(message, webhook_url):
    """Send message to Slack via webhook."""
    payload = {
        "text": message
    }
    
    try:
        response = requests.post(webhook_url, json=payload, timeout=10)
        response.raise_for_status()
        return True, "Message sent successfully"
    except requests.exceptions.RequestException as e:
        return False, f"Failed to send message: {str(e)}"


def main():
    parser = argparse.ArgumentParser(description="Send notifications to Slack")
    parser.add_argument("--message", "-m", required=True, help="Message to send to Slack")
    parser.add_argument("--env-file", default=".env", help="Path to .env file (default: .env)")
    
    args = parser.parse_args()
    
    # Load environment variables
    load_env_file(args.env_file)
    
    # Get webhook URL from environment
    webhook_url = os.getenv("SLACK_WEBHOOK_URL")
    if not webhook_url:
        print("Error: SLACK_WEBHOOK_URL not found in environment variables")
        print("Please add SLACK_WEBHOOK_URL to your .env file")
        sys.exit(1)
    
    # Send message
    success, result = send_slack_message(args.message, webhook_url)
    
    if success:
        print(f"✅ {result}")
        sys.exit(0)
    else:
        print(f"❌ {result}")
        sys.exit(1)


if __name__ == "__main__":
    main()