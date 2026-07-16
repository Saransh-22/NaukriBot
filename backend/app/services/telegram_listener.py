from telethon import events
from app.services.telegram import client
from app.services.context_builder import build_context
from app.services.pipeline import process_message

PLACEMENT_GROUP_ID = -1002338756051

@client.on(events.NewMessage(chats=[PLACEMENT_GROUP_ID]))
async def new_message(event):
    context = await build_context(event)
    await process_message(context)