# API Foundation

All backend routes are under `/api/v1`. Authenticated routes require a Supabase access token:

```
Authorization: Bearer <supabase_access_token>
```

The backend validates the token against Supabase Auth. The service-role key is used only on the server and must never be sent to the browser.

## Implemented backend endpoints

### GET /api/v1/health
Returns a development-scaffold health response. It does not verify database, storage, authentication, or model availability.

### POST /api/v1/images/validate
Accepts one multipart image file and validates JPEG/PNG/WEBP content, size, dimensions, and single-frame format in memory.

### POST /api/v1/scans
Authenticated multipart upload. Stores the image in the private bucket, records metadata, and creates a queued `analysis_jobs` row. Upload success does not mean inference has run.

### GET /api/v1/scans
Returns the authenticated user's most recent 50 scan records.

### GET /api/v1/scans/{scan_id}
Returns a scan owned by the authenticated user and a short-lived signed URL for its private image.

### GET /api/v1/analysis-jobs/{job_id}
Returns the status of an analysis job owned by the authenticated user. A separate worker/queue integration is still required to consume these jobs and persist results.

## Internal inference service

The independent research inference container lives in `ml/Dockerfile.inference`. It exposes `GET /health`, `GET /ready`, and authenticated `POST /v1/predict` on port 8080. It requires a private `INFERENCE_API_TOKEN`, trusted mounted model checkpoint, architecture, and ordered label map. Do not expose it publicly without network restrictions and service-to-service authentication.

## Configuration and research safety

Set backend Supabase credentials only on the backend. Keep the storage bucket private. The inference service token and model artifact path belong only in its private service environment. Never expose service-role keys or inference tokens through browser variables.

This is a research prototype, not a clinically validated diagnostic system. Outputs must not be used for diagnosis, treatment, triage, or other patient-care decisions. Do not upload identifiable patient information unless the project has appropriate approvals, consent, and operational safeguards.
