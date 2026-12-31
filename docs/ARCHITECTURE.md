# Architecture

## Principles
1. **Local-first:** capture, models, inference, reconstruction, and scene outputs stay on user devices by default.
2. **Portable core:** geometry and scan logic do not depend on Windows APIs or a GPU.
3. **Replaceable inference:** DA3 is an adapter; ggml types must not leak into the domain layer.
4. **Evidence-aware geometry:** preserve confidence, camera intrinsics/extrinsics, coordinate frames, and provenance.
5. **Graceful capability:** mobile depth and desktop GPU acceleration are optional with RGB/CPU fallbacks.
6. **Versioned boundaries:** scan packages and dashboard integration contracts are versioned.

## Component view
```mermaid
flowchart LR
 Phone[Mobile Capture] --> Package[Versioned Scan Package]
 Package --> Ingest[Windows Ingest and Validation]
 Ingest --> Inference[Depth and Pose Adapter]
 Inference --> Fusion[Multi-view Geometry Fusion]
 Fusion --> Scene[PLY and GLB Scene]
 Scene --> Semantics[Room and Object Understanding]
 Semantics --> Anchors[Device-to-Scene Anchors]
 Anchors --> Dashboard[Home-Control Dashboard]
```

## Runtime placement
- **Mobile:** RGB frames, timestamps, optional calibration and ARCore Raw Depth/confidence. Check capability at runtime.
- **Windows:** package validation, frame selection, DA3 inference, pose alignment, fusion, semantic processing, and exports.
- **Dashboard:** consumes stable scene/device contracts; it does not own reconstruction inference.

## Inference boundary
Initial candidate: [depth-anything.cpp](https://github.com/localai-org/depth-anything.cpp), which publishes a C API and ggml CPU/Vulkan backend options. Pin and review an upstream revision before integration. Record model ID/license, upstream revision, ABI, backend, and preprocessing settings.

Do not assume the RX 580 Vulkan path works merely because the backend exists. Verify the installed Windows driver, Vulkan enumeration, VRAM behavior, and numerical parity on the actual card. CPU remains the fallback.

## Reconstruction stages
1. Frame selection and blur/duplicate filtering.
2. Per-frame depth, confidence, intrinsics, and pose inference.
3. Multi-view consistency and pose alignment.
4. Confidence-weighted filtering and fusion.
5. Surface/mesh generation and hole handling.
6. Semantic room/object extraction.
7. Coordinate-frame calibration and user correction.
8. Export and device mapping.

A depth map is not a complete room model. Metric scale, calibration, pose consistency, and semantic labels must be validated independently.

## Implemented boundary
Milestone 0 supplies portable point-cloud types, validation, ASCII PLY export, CLI diagnostics, and tests. Neural inference and semantic understanding are not implemented yet.
