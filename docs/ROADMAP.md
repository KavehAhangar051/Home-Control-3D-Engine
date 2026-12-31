# Roadmap

## Milestone 0 — portable foundation
- [x] Repository conventions and privacy rules
- [x] Portable C++17 geometry types and validation
- [x] ASCII PLY export and sample CLI
- [x] CMake/CTest and Windows/Linux CI
- [x] Architecture and scan-format contract

## Milestone 1 — photo/video reconstruction path
- [x] Pin upstream depth-anything.cpp revision
- [x] Add optional shared C API runtime build
- [x] Add still-image point-cloud reconstruction
- [x] Add FFmpeg video frame sampling
- [x] Add streaming multi-view fusion and GLB point-cloud export
- [x] Add GLB contract and Python tests
- [ ] Verify full Windows runtime build and real model inference
- [ ] Verify RX 580 Vulkan only after CPU path is stable

## Milestone 2 — dashboard scene viewer
- [x] Import local GLB without uploading home scans
- [x] Orbit, pan, zoom, and fit-to-view
- [x] Show reconstruction metadata and scale warning
- [ ] Persist scenes only after explicit user save

## Milestone 3 — calibration and scene editing
- [ ] Metric scale calibration and coordinate-frame contract
- [ ] Basic room/plane annotation and manual correction
- [ ] Stable device anchors only after calibration

## Milestone 4 — mobile capture
- [ ] Android capture prototype
- [ ] Optional ARCore Depth/Raw Depth capability detection
- [ ] RGB-only fallback for unsupported phones
- [ ] Offline scan package transfer to Windows

## Milestone 5 — semantic home model
- [ ] Room and plane segmentation
- [ ] Doors/windows/openings and furniture labels
- [ ] Manual correction tools and confidence display
- [ ] Persistent room/fixture identifiers

## Exit criteria
A milestone is complete only when acceptance tests, documented limitations, and reproducible build steps exist. Do not call a point cloud a complete semantic or dimensionally accurate home model.
