import hashlib
import re
from app.db.chroma import collection

_seen_hashes = set()

def is_exact_duplicate(document: str) -> bool:
    # Normalize text: lowercase and remove all non-alphanumeric characters (including spaces, emojis, punctuation)
    normalized = re.sub(r'\W+', '', document.lower())
    if not normalized:
        return False
        
    doc_hash = hashlib.sha256(normalized.encode('utf-8')).hexdigest()
    if doc_hash in _seen_hashes:
        return True
    _seen_hashes.add(doc_hash)
    return False

def is_duplicate(document: str) -> bool:
    if is_exact_duplicate(document):
        return True

    try:
        result = collection.query(
            query_texts=[document],
            n_results=1,
        )
        ids = result.get("ids", [[]])[0]
        if not ids:
            return False
        distance = result["distances"][0][0]
        # Relaxed threshold to catch slight variations
        return distance < 0.15

    except Exception as e:
        print(f"ChromaDB query error: {e}")
        return False


def save_embedding(job_id: str, document: str):
    collection.add(
        ids=[job_id],
        documents=[document],
    )