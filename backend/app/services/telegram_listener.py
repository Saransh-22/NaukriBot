from telethon import events
from app.services.telegram import client
from app.services.context_builder import build_context
from app.services.pipeline import process_message

@client.on(events.NewMessage)
async def new_message(event):
    context = await build_context(event)
    await process_message(context)