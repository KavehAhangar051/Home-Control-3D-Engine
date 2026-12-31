# Scan package format (proposed v1)

A scan package is a self-contained directory:
```text
my-room-scan/
  scan.json
  frames/frame-000001.jpg
  frames/frame-000002.jpg
  depth/frame-000001.png                 # optional
  depth/frame-000001-confidence.png      # optional
  calibration/camera.json                # optional
```

## Manifest example
```json
{
  "format": "home-control-scan",
  "format_version": 1,
  "scan_id": "local-generated-uuid",
  "created_at": "2026-12-31T00:00:00Z",
  "coordinate_convention": "right-handed-y-up",
  "capture_device": {"platform": "android", "depth_capability": "arcore-raw-depth"},
  "frames": [{
    "id": "frame-000001",
    "image": "frames/frame-000001.jpg",
    "timestamp_ns": 1000000000,
    "depth": "depth/frame-000001.png",
    "confidence": "depth/frame-000001-confidence.png"
  }],
  "calibration": "calibration/camera.json"
}
```
Illustrative only: the current CLI does not parse this yet. The ingestion milestone will add a strict parser and published JSON Schema.

## Contract rules
- Paths are relative to scan root; reject absolute paths and traversal segments such as `..`.
- Never require network URLs for frame/depth assets.
- Preserve monotonic capture timestamps when available.
- RGB, depth, and confidence dimensions/frame identities must agree.
- Intrinsics, distortion, and poses must declare units and coordinate conventions.
- Missing depth/calibration is valid for RGB-only scans.
- Preserve source hashes and model provenance in generated artifacts.
- Do not store street addresses or household identity by default.
