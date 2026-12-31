# Quality gates

## Core
- Point coordinates must be finite.
- Confidence must be finite and in [0, 1].
- Exporters validate input before creating output files.
- File writes report errors.
- Tests use synthetic fixtures only.

## Inference integration (future)
- Verify upstream ABI at startup.
- Validate tensor dimensions and finite values.
- Preserve intrinsics/extrinsics and confidence.
- Test CPU output against pinned reference fixtures.
- Compare Vulkan and CPU output within documented tolerances.
- Bound thread count, image dimensions, frame count, and memory.

## Reconstruction (future)
- Reject or flag low-confidence geometry.
- Measure multi-view consistency and pose residuals.
- Separate metric-scale confidence from visual plausibility.
- Preserve calibration and coordinate-frame metadata.
- Require user calibration before device placement is dimensionally reliable.

## Privacy
- No telemetry by default.
- No sample home imagery in source control.
- Redact local paths and personal metadata from diagnostics.
