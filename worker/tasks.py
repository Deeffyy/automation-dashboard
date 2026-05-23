import asyncio
import logging
from worker.celery_app import celery_app
from app.tasks.executor import execute_http_request, execute_notification, execute_db_cleanup

logger = logging.getLogger(__name__)


@celery_app.task(bind=True, max_retries=3)
def run_http_job(self, config: dict):
    try:
        result = asyncio.get_event_loop().run_until_complete(execute_http_request(config))
        logger.info(f"HTTP job completed: {result}")
        return result
    except Exception as exc:
        logger.error(f"HTTP job failed: {exc}")
        raise self.retry(exc=exc, countdown=60)


@celery_app.task(bind=True)
def run_notification_job(self, config: dict):
    result = asyncio.get_event_loop().run_until_complete(execute_notification(config))
    return result


@celery_app.task(bind=True)
def run_cleanup_job(self, config: dict):
    result = asyncio.get_event_loop().run_until_complete(execute_db_cleanup(config))
    return result
