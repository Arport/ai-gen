from __future__ import annotations

from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from .schemas import GenerationDetail, GenerationRequest, GenerationResponse
from .services import GenerationService

API_KEY = "startup-demo-key"


app = FastAPI(title="Startup Kling-like AI Generator", version="0.1.0")
templates = Jinja2Templates(directory="app/templates")
service = GenerationService()


def require_api_key(x_api_key: str | None = Header(default=None)) -> None:
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/preview", response_class=HTMLResponse)
def preview(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(request=request, name="preview.html")


@app.post("/v1/generations", response_model=GenerationResponse, dependencies=[Depends(require_api_key)])
def create_generation(payload: GenerationRequest) -> GenerationResponse:
    job = service.create_generation(payload)
    return GenerationResponse(job_id=job.job_id, status=job.status, created_at=job.created_at)


@app.get("/v1/generations/{job_id}", response_model=GenerationDetail, dependencies=[Depends(require_api_key)])
def get_generation(job_id: str) -> GenerationDetail:
    job = service.get_generation(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job
