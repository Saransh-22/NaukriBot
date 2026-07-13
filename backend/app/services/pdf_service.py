from pathlib import Path
import fitz

async def download_attachment(event):
    if not event.document:
        return []

    Path("downloads").mkdir(exist_ok=True)
    file_path = await event.download_media("downloads/")
    return [file_path]


def extract_pdf_text(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()

    doc.close()
    return text