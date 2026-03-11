from __future__ import annotations

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class JobStatus(str, Enum):
    QUEUED = "queued"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class GenerationRequest(BaseModel):
    prompt: str = Field(min_length=5, max_length=1000)
    duration_seconds: int = Field(default=5, ge=2, le=30)
    aspect_ratio: str = Field(default="16:9")


class GenerationResponse(BaseModel):
    job_id: str
    status: JobStatus
    created_at: datetime


class GenerationDetail(BaseModel):
    job_id: str
    prompt: str
    duration_seconds: int
    aspect_ratio: str
    status: JobStatus
    output_url: str | None = None
    error_message: str | None = None
    created_at: datetime
    updated_at: datetime
