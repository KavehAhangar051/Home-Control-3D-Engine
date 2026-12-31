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
 Phone[Mobile Capture] --> Package[Photo or Video]
 Package --> Ingest[Local frame sampling]
 Ingest --> Inference[Depth Anything 3 C API]
 Inference --> Fusion[Multi-view point-cloud fusion]
 Fusion --> Scene[GLB point cloud]
 Scene --> Dashboard[Home-Control 3D Spatial Viewer]
```

## Runtime placement
- **Mobile:** capture source photos/videos. The first iteration does not require a mobile capture app.
- **Windows:** frame sampling, DA3 inference, pose alignment, point-cloud fusion, and GLB export.
- **Dashboard:** imports and renders the GLB locally; it does not own reconstruction inference.

## Inference boundary
Initial integration: depth-anything.cpp at pinned revision 14f7461d1f704761a038ac9f50dbde8fdb7275e2. It publishes a flat C API, CPU and optional GPU backends, multi-view point-cloud and streaming fusion APIs. Model identity and license remain separate from engine/dependency licensing.

CPU is the baseline. Vulkan is not enabled by default; verify the actual Windows driver, Vulkan enumeration, memory use, and numerical stability on the RX 580 before enabling it.

## Reconstruction stages
1. Single photo or video frame sampling.
2. Per-frame depth, confidence, intrinsics, and camera pose inference.
3. Multi-view pose alignment and confidence filtering.
4. Streaming point-cloud fusion for longer clips.
5. Colored GLB point-cloud export.
6. Local dashboard import and interactive inspection.
7. Later: metric calibration, semantic extraction, and device anchors.

A point cloud is not a complete room model. Single-view output cannot infer occluded surfaces; video quality depends on coverage and visual overlap. Metric scale and semantic labels must be validated independently.

## Implemented boundary
The portable core supplies point-cloud types, validation, ASCII PLY export, CLI diagnostics, and tests. The first reconstruction path optionally builds the pinned depth-anything.cpp shared C API, samples video frames with FFmpeg, uses DA3 single-image or multi-view streaming point-cloud APIs, and exports a GLB point cloud for the dashboard. Semantic understanding and metric calibration are not implemented.
