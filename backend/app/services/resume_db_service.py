from sqlalchemy import delete, select

from app.db.database import AsyncSessionLocal
from app.models.resume import Resume


async def save_resume(filename: str, extracted_text: str):

    async with AsyncSessionLocal() as session:

        # Delete previously uploaded resume
        await session.execute(delete(Resume))

        resume = Resume(
            filename=filename,
            extracted_text=extracted_text,
            embedding_id="",
        )

        session.add(resume)

        await session.commit()
        await session.refresh(resume)
        return resume


async def get_resume():

    async with AsyncSessionLocal() as session:

        result = await session.execute(
            select(Resume).order_by(Resume.uploaded_at.desc())
        )

        return result.scalars().first()