from app.infra.celery_app import celery_app
import asyncio
import httpx
from app.services.openrouter_client import call_openrouter
from app.core.config import settings


@celery_app.task
def llm_request(chat_id: int, text: str):
    response = asyncio.run(call_openrouter(text))

    url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"

    data = {
        "chat_id": chat_id,
        "text": response
    }

    try:
        httpx.post(url, json=data, timeout=10)
    except Exception as e:
        print(f"Telegram send error: {e}")
