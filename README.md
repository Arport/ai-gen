# Startup Kling-Like AI Generator (MVP)

Ini fondasi aplikasi **AI generate video** ala Kling untuk kebutuhan startup: cepat validasi pasar, mudah diintegrasikan ke model/provider berbeda.

## MVP Scope
- Auth sederhana via `x-api-key`.
- Buat job generation dari prompt.
- Polling status job.
- Simulasi pipeline async (`queued -> processing -> completed`).
- Struktur siap dihubungkan ke provider model nyata.

## Arsitektur (MVP)
- `FastAPI` sebagai API layer.
- Service layer untuk orkestrasi job.
- In-memory repository (nanti bisa ganti Redis/Postgres).
- Mock provider untuk simulasi generate.

## Endpoint
- `GET /health` : health check.
- `GET /preview` : halaman web preview interaktif.
- `POST /v1/generations` : submit job generation.
- `GET /v1/generations/{job_id}` : cek status hasil generation.

## Menjalankan
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Buka `http://127.0.0.1:8000/preview` untuk coba generate dari UI sederhana.

## Testing
```bash
pytest -q
```

## Next Steps untuk versi startup production
1. Tambah auth user + billing per credit.
2. Queue broker (Redis + Celery/RQ) untuk worker terpisah.
3. Integrasi provider model video (internal / third-party).
4. Storage hasil (S3-compatible) + signed URL.
5. Moderasi prompt + observability + rate limit.
