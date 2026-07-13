import app.services.telegram_listener

from app.services.telegram import client
from app.core.config import settings


async def start_telegram():
    await client.start(phone=settings.TELEGRAM_PHONE)

    print("✅ Telegram Connected")

    await client.run_until_disconnected()