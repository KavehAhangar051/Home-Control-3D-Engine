# ADR 0001: Local-first runtime
- **Status:** Accepted
- **Date:** 2026-12-31

## Context
Indoor photos, videos, depth maps, and geometry can reveal sensitive household details. The engine must work without internet access.

## Decision
Capture ingestion, model inference, reconstruction, and scene storage run locally by default. Network transfer is limited to explicit user-controlled export or future explicitly enabled local-network integration. No telemetry or cloud inference is part of the baseline.

## Consequences
- Privacy and offline operation are architectural requirements.
- Models are downloaded separately and used from local storage.
- Diagnostics must avoid scan paths and household data unless explicitly exported.
- Optional integrations require opt-in and a documented threat model.
