# Roadmap

## Milestone 0 — portable foundation (current)
- [x] Repository conventions and privacy rules
- [x] Portable C++17 geometry types and validation
- [x] ASCII PLY export and sample CLI
- [x] CMake/CTest and Windows/Linux CI
- [x] Architecture and scan-format contract

## Milestone 1 — scan package ingestion
- [ ] Versioned manifest parser and JSON Schema validation
- [ ] Frame inventory, hashes, timestamps, safe path handling
- [ ] Calibration/depth sidecar ingestion
- [ ] CLI validation and deterministic reports
- [ ] Synthetic test fixtures

## Milestone 2 — Depth Anything 3 adapter
- [ ] Pin upstream depth-anything.cpp revision
- [ ] Verify C API ABI and model workflow
- [ ] CPU inference adapter and parity fixtures
- [ ] Windows library packaging
- [ ] Optional Vulkan build and RX 580 verification
- [ ] Model/license metadata and resource limits

## Milestone 3 — multi-view reconstruction
- [ ] Frame sampling and camera pose handling
- [ ] Confidence filtering and pose alignment
- [ ] Point-cloud fusion and coordinate-frame alignment
- [ ] GLB export and reconstruction quality metrics
- [ ] Real-room calibration workflow

## Milestone 4 — mobile capture
- [ ] Android capture prototype
- [ ] Optional ARCore Depth/Raw Depth capability detection
- [ ] RGB-only fallback for unsupported phones
- [ ] Offline scan package transfer to Windows
- [ ] Capture quality guidance and privacy controls

## Milestone 5 — semantic home model
- [ ] Room and plane segmentation
- [ ] Doors/windows/openings and furniture labels
- [ ] Manual correction tools and confidence display
- [ ] Persistent room/fixture identifiers

## Milestone 6 — Home-Control integration
- [ ] Versioned scene API
- [ ] Device anchors in stable world coordinates
- [ ] Calibration and re-scan alignment
- [ ] Dashboard 3D viewer and device overlays

## Exit criteria
A milestone is complete only when acceptance tests, documented limitations, and reproducible build steps exist. Do not call a point cloud a complete semantic or dimensionally accurate home model.
