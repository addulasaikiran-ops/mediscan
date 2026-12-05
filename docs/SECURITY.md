# Security Baseline

## Current scaffold limitations
The initial API is a development scaffold. It does not yet provide user authentication, authorization, persistent storage, rate limiting, malware scanning, durable job processing, or audit logging. Do not expose it publicly or upload patient data.

## Required before sensitive images
- Supabase Auth token verification in the API.
- Ownership checks for every image, analysis, report, and model resource.
- Private object storage with short-lived signed URLs.
- File signature validation, size/dimension limits, and decompression-bomb protection.
- DICOM metadata review and de-identification policy.
- Rate limiting and abuse protection.
- Secure secrets management.
- Audit logging with sensitive values excluded.
- Retention, deletion, backups, and incident response.
- HTTPS, restrictive CORS, and dependency/container vulnerability review.

Never commit credentials, service-role keys, signing keys, populated environment files, or patient data. The frontend must never receive a Supabase service-role key.
