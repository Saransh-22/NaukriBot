import uuid
from datetime import date, datetime
from sqlalchemy import Date, DateTime, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from app.db.database import Base

class Job(Base):
    __tablename__ = "jobs"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    company: Mapped[str] = mapped_column(Text)
    role: Mapped[str] = mapped_column(Text)
    job_type: Mapped[str] = mapped_column(Text)
    batch: Mapped[str] = mapped_column(Text)
    location: Mapped[str] = mapped_column(Text)
    salary: Mapped[str] = mapped_column(Text)
    deadline: Mapped[str] = mapped_column(Text)
    apply_link: Mapped[str] = mapped_column(Text)
    description: Mapped[str] = mapped_column(Text)
    raw_message: Mapped[str] = mapped_column(Text)
    source: Mapped[str] = mapped_column(Text)
    embedding_id: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(
        Text,
        default="Not Applied",
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )