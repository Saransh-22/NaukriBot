from app.db.chroma import collection

def is_duplicate(document: str) -> bool:
    try:
        result = collection.query(
            query_texts=[document],
            n_results=1,
        )
        ids = result.get("ids", [[]])[0]
        if not ids:
            return False

        distance = result["distances"][0][0]
        print(f"Similarity Distance : {distance}")
        return distance < 0.05
    except Exception:
        return False


def save_embedding(job_id: str, document: str):
    collection.add(
        ids=[job_id],
        documents=[document],
    )