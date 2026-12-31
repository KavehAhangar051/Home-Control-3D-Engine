# Home-Control 3D Engine

An offline-first, Windows-first 3D environment reconstruction engine for the Home-Control ecosystem. The project is designed to turn mobile room scans (photos, video, optional depth data) into inspectable 3D geometry and, later, a semantic home model that can anchor smart-home devices to physical locations.

> **Status: foundation / early development.** The repository currently establishes the project contract and portable geometry core. Depth Anything 3 inference, multi-view fusion, semantic understanding, and mobile capture are planned integrations, not yet shipped features.

## Goals

- Reconstruct indoor spaces from multiple photos or video captured by a phone.
- Keep capture data and inference local; no cloud upload is required by the architecture.
- Use a replaceable C++ inference adapter around [depth-anything.cpp](https://github.com/localai-org/depth-anything.cpp).
- Prefer measured depth when available; preserve camera calibration, confidence, and provenance.
- Produce open 3D artifacts (PLY / GLB) and a stable scan package for later dashboard integration.
- Keep Windows x64 as the first-class desktop target while preserving a portable C++ core.

## Planned pipeline

1. **Capture (mobile):** RGB frames, timestamps, camera intrinsics/poses when available, and optional ARCore Raw Depth + confidence.
2. **Ingest:** validate a versioned scan package and its metadata.
3. **Inference:** estimate depth, confidence, and camera pose using a selected DA3 model/backend.
4. **Reconstruction:** align views, reject low-confidence points, fuse geometry, and export point clouds / meshes.
5. **Understanding:** detect rooms, surfaces, openings, furniture, and user-placed smart devices.
6. **Home-Control integration:** exchange a versioned scene/device-coordinate contract with the dashboard.

## Hardware strategy

- **Intel CPU:** supported baseline; CPU inference is the fallback.
- **AMD Radeon RX 580:** investigate the upstream ggml Vulkan backend on the actual Windows driver. GPU acceleration stays optional until verified on this card and driver.
- **Mobile CPU/GPU:** capture and lightweight preprocessing first; full reconstruction can be deferred to the Windows engine.
- **Android depth:** ARCore Depth / Raw Depth is an optional capability, not a universal requirement. The app must check device support and retain an RGB-only fallback.

No exact performance or metric-accuracy claim is made until benchmarked on the target PC and phones.

## Repository layout

- `engine/core` — portable geometry and scan-domain types.
- `apps/cli` — local command-line entry point.
- `tests` — dependency-free core tests.
- `docs` — architecture, data format, decisions, and build instructions.
- `.github/workflows` — Windows and Linux build/test verification.

## Build (Windows)

Requirements: Visual Studio 2022 with the C++ workload, CMake 3.24+, and Git.

```powershell
cmake -S . -B build -G "Visual Studio 17 2022" -A x64
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
.\build\apps\cli\Release\hc3d.exe doctor
```

## Build (Linux)

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
./build/apps/cli/hc3d doctor
```

## Current milestone

**Milestone 0 — repository foundation:** project structure, portable geometry primitives, ASCII PLY export, CLI diagnostics, tests, CI, and architecture/data-contract documentation.

Next: scan-package ingestion, then a Windows adapter for the upstream DA3 C API and multi-view reconstruction. See [the roadmap](docs/ROADMAP.md).

## Privacy

Do not commit real home photos, videos, depth maps, scans, model weights, API tokens, or personal location data. Scan data and downloaded model files are local runtime assets and are ignored by Git.

## License

Project source: MIT. Third-party models and dependencies retain their own licenses. In particular, verify the license of each selected Depth Anything 3 checkpoint before distribution; the model license is independent of the inference engine's license.
