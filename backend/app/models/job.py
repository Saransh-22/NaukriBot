import uuid
from datetime import datetime
from sqlalchemy import Text, DateTime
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
    internship_duration: Mapped[str] = mapped_column(
        Text,
        default=""
    )
    internship_stipend: Mapped[str] = mapped_column(
        Text,
        default=""
    )
    fte_salary: Mapped[str] = mapped_column(
        Text,
        default=""
    )
    degrees: Mapped[str] = mapped_column(
        Text,
        default=""
    )
    branches: Mapped[str] = mapped_column(
        Text,
        default=""
    )
    cgpa: Mapped[str] = mapped_column(
        Text,
        default=""
    )
    skills: Mapped[str] = mapped_column(
        Text,
        default=""
    )
    selection_process: Mapped[str] = mapped_column(
        Text,
        default=""
    )
    website: Mapped[str] = mapped_column(
        Text,
        default=""
    )
    company_type: Mapped[str] = mapped_column(
        Text,
        default=""
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
    match_score: Mapped[int] = mapped_column(
    default=0,
    )   

    match_reason: Mapped[str] = mapped_column(
    Text,
    default="",
    )