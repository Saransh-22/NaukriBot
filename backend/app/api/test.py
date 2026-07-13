from fastapi import APIRouter
from app.db.chroma import collection

router = APIRouter()

@router.get("/chroma-test")
async def chroma_test():

    collection.add(
        ids=["1"],
        documents=["Amazon SDE Intern Bangalore Python AWS"],
    )

    results = collection.query(
        query_texts=["Amazon Internship"],
        n_results=1,
    )

    return results