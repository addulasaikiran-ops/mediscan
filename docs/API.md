# API Foundation

## Implemented endpoints

### GET /api/v1/health
Returns a development-scaffold health response. It does not verify database, storage, authentication, or model availability.

### POST /api/v1/images/validate
Accepts one multipart image file and validates JPEG, PNG, or WEBP content, size, and dimensions in memory. It does not persist the image, create a research image record, authenticate users, or run inference. Do not expose this endpoint publicly or send sensitive images until authentication and operational controls are implemented.

## Planned endpoints
Authenticated image storage, analysis jobs, model registry, history, analytics, and explanation endpoints are not implemented. See [System Architecture](SYSTEM_ARCHITECTURE.md).
