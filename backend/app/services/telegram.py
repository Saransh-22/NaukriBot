from telethon import TelegramClient
from app.core.config import settings

client = TelegramClient(
    "naukribot_session",
    settings.TELEGRAM_API_ID,
    settings.TELEGRAM_API_HASH,
)