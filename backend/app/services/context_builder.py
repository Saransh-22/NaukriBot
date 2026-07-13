from app.services.pdf_service import extract_pdf_text

async def build_context(event):
    message = event.raw_text or ""
    context = message
    if event.document:
        pdf_path = await event.download_media("downloads/")
        pdf_text = extract_pdf_text(pdf_path)
        context += "\n\n========== PDF ==========\n\n"
        context += pdf_text
    return context