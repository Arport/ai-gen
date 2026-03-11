from __future__ import annotations

import asyncio
from dataclasses import dataclass
from datetime import datetime, UTC
from uuid import uuid4

from .schemas import GenerationDetail, GenerationRequest, JobStatus


@dataclass
class GenerationJob:
    job_id: str
    prompt: str
    duration_seconds: int
    aspect_ratio: str
    status: JobStatus
    output_url: str | None
    error_message: str | None
    created_at: datetime
    updated_at: datetime


class GenerationService:
    def __init__(self) -> None:
        self._jobs: dict[str, GenerationJob] = {}

    def create_generation(self, request: GenerationRequest) -> GenerationJob:
        now = datetime.now(UTC)
        job = GenerationJob(
            job_id=str(uuid4()),
            prompt=request.prompt,
            duration_seconds=request.duration_seconds,
            aspect_ratio=request.aspect_ratio,
            status=JobStatus.QUEUED,
            output_url=None,
            error_message=None,
            created_at=now,
            updated_at=now,
        )
        self._jobs[job.job_id] = job
        asyncio.create_task(self._process_job(job.job_id))
        return job

    def get_generation(self, job_id: str) -> GenerationDetail | None:
        job = self._jobs.get(job_id)
        if not job:
            return None
        return GenerationDetail(**job.__dict__)

    async def _process_job(self, job_id: str) -> None:
        job = self._jobs.get(job_id)
        if not job:
            return

        job.status = JobStatus.PROCESSING
        job.updated_at = datetime.now(UTC)

        await asyncio.sleep(0.2)

        try:
            safe_id = job.job_id.replace("-", "")[:10]
            job.output_url = f"https://cdn.startup-kling.local/videos/{safe_id}.mp4"
            job.status = JobStatus.COMPLETED
            job.updated_at = datetime.now(UTC)
        except Exception as exc:  # pragma: no cover
            job.status = JobStatus.FAILED
            job.error_message = str(exc)
            job.updated_at = datetime.now(UTC)
