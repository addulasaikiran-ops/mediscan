# API Foundation

All routes are under `/api/v1`. Authenticated routes require a Supabase access token:

```
Authorization: Bearer <supabase_access_token>
```

The API validates the token against Supabase Auth. The service-role key is used only on the server and must never be sent to the browser.

## Implemented endpoints

### GET /api/v1/health
Returns a development-scaffold health response. It does not verify database, storage, authentication, or model availability.

### POST /api/v1/images/validate
Accepts one multipart image file and validates JPEG, PNG, or WEBP content, size, dimensions, and single-frame format in memory. It does not persist the image, create a research image record, authenticate users, or run inference.

### POST /api/v1/scans
Authenticated multipart upload. Validates the image, stores it in the private `research-images` bucket under `<user_id>/<scan_uuid>.<ext>`, records metadata in `scans`, and creates a queued `analysis_jobs` row. A successful response means the file and metadata were stored; it does **not** mean inference has run.

### GET /api/v1/scans
Returns the authenticated user's most recent 50 scan records.

### GET /api/v1/scans/{scan_id}
Returns a scan owned by the authenticated user and a short-lived signed URL for its private image. The URL lifetime is configured by `SIGNED_URL_TTL_SECONDS`.

### GET /api/v1/analysis-jobs/{job_id}
Returns the status of an analysis job owned by the authenticated user. No worker is connected yet, so jobs remain queued until a worker is implemented.

## Configuration

Set `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, and optionally `SUPABASE_STORAGE_BUCKET` in the backend environment. The bucket must remain private. Never commit populated environment files or expose the service-role key through a `NEXT_PUBLIC_*` variable.

## Research safety

This is a research prototype, not a clinically validated diagnostic system. Outputs must not be used for diagnosis, treatment, triage, or other patient-care decisions. Do not upload identifiable patient information unless the project has appropriate approvals, consent, and operational safeguards.
