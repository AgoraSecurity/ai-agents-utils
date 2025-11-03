# AI Agents Utils

Utility scripts for AI agents and automation.

## Slack Notify Script

A simple script to send notifications to Slack via webhooks.

### Setup

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your Slack webhook URL:
   ```
   SLACK_WEBHOOK_URL=https://hooks.slack.com/services/YOUR/WEBHOOK/URL
   ```

3. Get your Slack webhook URL from: https://api.slack.com/messaging/webhooks

### Usage

Send a message to Slack:
```bash
python slack_notify.py --message "Project is complete"
```

Or use the short form:
```bash
python slack_notify.py -m "Deployment finished successfully"
```

### Example Use Cases

- AI agent completion notifications
- Build/deployment status updates
- Error alerts
- Progress updates

### Exit Codes

- `0`: Message sent successfully
- `1`: Error occurred (missing webhook URL, network error, etc.)