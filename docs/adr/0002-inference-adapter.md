# ADR 0002: Isolate depth inference behind an adapter
- **Status:** Accepted
- **Date:** 2026-12-31

## Context
Depth Anything 3 inference has its own ABI, backend options, model formats, and model-specific licensing. Geometry and scan logic must remain testable without a model installed.

## Decision
The core domain layer depends on an engine-owned inference interface. The first implementation candidate is the public C API from depth-anything.cpp. Pin and review the upstream revision when integration begins; do not copy upstream source without license review.

## Consequences
- Core tests run without multi-gigabyte model downloads.
- CPU inference remains baseline; Vulkan is optional.
- Runtime metadata records model ID/license, upstream revision, ABI, backend, and preprocessing settings.
- Replacing the inference engine does not require rewriting scan ingestion or geometry types.
