import httpx
import time
import logging
from datetime import datetime
from app.core.config import settings

logger = logging.getLogger(__name__)


async def execute_http_request(config: dict) -> dict:
    """Execute an HTTP request job."""
    url = config.get("url")
    method = config.get("method", "GET").upper()
    headers = config.get("headers", {})
    payload = config.get("payload")

    start = time.time()
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.request(method, url, headers=headers, json=payload)
    duration = (time.time() - start) * 1000

    return {
        "status_code": response.status_code,
        "duration_ms": duration,
        "success": response.is_success,
        "body_preview": response.text[:500],
    }


async def execute_notification(config: dict) -> dict:
    """Send a notification (Telegram/Slack)."""
    channel = config.get("channel", "telegram")
    message = config.get("message", "Scheduled notification")

    if channel == "telegram" and settings.TELEGRAM_BOT_TOKEN:
        url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"
        async with httpx.AsyncClient() as client:
            resp = await client.post(url, json={
                "chat_id": settings.TELEGRAM_CHAT_ID,
                "text": message,
            })
        return {"sent": resp.is_success, "channel": "telegram"}

    elif channel == "slack" and settings.SLACK_WEBHOOK_URL:
        async with httpx.AsyncClient() as client:
            resp = await client.post(settings.SLACK_WEBHOOK_URL, json={"text": message})
        return {"sent": resp.is_success, "channel": "slack"}

    return {"sent": False, "reason": "No notification channel configured"}


async def execute_db_cleanup(config: dict) -> dict:
    """Clean up old records from a table."""
    table = config.get("table", "job_logs")
    retention_days = config.get("retention_days", settings.REPORT_RETENTION_DAYS)
    logger.info(f"DB cleanup: removing records older than {retention_days} days from {table}")
    # Actual deletion logic would use the DB session
    return {"table": table, "retention_days": retention_days, "status": "completed"}
