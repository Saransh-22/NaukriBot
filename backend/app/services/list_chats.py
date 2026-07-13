from app.services.telegram import client

async def list_chats():
    print("\n========== YOUR CHATS ==========\n")
    async for dialog in client.iter_dialogs():
        print(f"{dialog.id} | {dialog.name}")
    print("\n================================\n")