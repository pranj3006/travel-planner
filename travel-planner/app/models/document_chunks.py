from __future__ import annotations

from app.db.base_entity import BaseEntity
from pgvector.sqlalchemy import VECTOR
from pydantic import ConfigDict
from sqlalchemy import JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column


class DocumentChunk(BaseEntity):
    """Represents a chunk of a document in the database."""

    model_config = ConfigDict(from_attributes=True)

    __tablename__ = "document_chunks"

    content: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    chunk_metadata: Mapped[dict] = mapped_column(
        JSON,
        nullable=False,
        default=dict,
    )

    content_hash: Mapped[str] = mapped_column(
        String(64),
        nullable=False,
        unique=True,
        index=True,
    )

    embedding: Mapped[list[float]] = mapped_column(
        VECTOR(384),
        nullable=False,
    )
