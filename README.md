# Home-Control 3D Engine

An offline-first, Windows-first reconstruction engine for Home-Control. It converts a photo or video into a colored 3D point cloud packaged as a glTF binary (.glb) that the dashboard can load locally.

> **Status:** the portable C++ geometry foundation and first local photo/video reconstruction workflow are implemented. The runtime is an optional, pinned Depth Anything 3 C API build. The output is a point cloud, not a watertight textured mesh or semantic BIM model.

## What it does

- **Photo:** infer depth and camera pose, back-project visible pixels, and export a colored GLB point cloud.
- **Video:** sample frames with FFmpeg, run overlapping multi-view inference, align/fuse views, and export one GLB point cloud.
- **Dashboard:** import the GLB into the Dashboard's 3D Spatial view; the file is read locally and is not uploaded.
- **Privacy:** model files and home scans remain local. Never commit private photos, videos, model weights, generated scans, or personal location data.

## Hardware

- Windows x64 / Intel CPU is the baseline; the upstream engine is built with its CPU backend by default.
- AMD Radeon RX 580 Vulkan acceleration is not enabled by default and must be validated on the actual Windows driver before use.
- No exact speed or measurement accuracy is claimed before a real scan on the target machine.

## Build the runtime (Windows)

Requirements: Visual Studio 2022 C++ workload, CMake 3.24+, Git with submodule support, Python 3.10+, and FFmpeg for video input.

```powershell
cmake -S . -B build -G "Visual Studio 17 2022" -A x64 -DHC3D_ENABLE_DA3_RUNTIME=ON
cmake --build build --config Release --parallel
```

This fetches depth-anything.cpp at a fixed commit and builds its shared C API library. CPU is the default; CUDA and Vulkan are deliberately disabled.

## Prepare the model

Follow the pinned upstream depth-anything.cpp README conversion steps for the official depth-anything/DA3-SMALL checkpoint and produce a GGUF file. Keep the model outside Git. Check the model card before redistribution; model weights have their own license.

## Reconstruct

Photo:

```powershell
python scripts/reconstruct.py --input .\room.jpg --model .\models\da3-small.gguf --engine .\path\to\depthanything.dll --output .\output\room.glb
```

Video (FFmpeg must be on PATH):

```powershell
python scripts/reconstruct.py --input .\room.mp4 --model .\models\da3-small.gguf --engine .\path\to\depthanything.dll --output .\output\room.glb --fps 0.5 --max-frames 80
```

See the full reconstruction guide at docs/integrations/RECONSTRUCTION.md and the dashboard scene contract at docs/integrations/SCENE-CONTRACT.md.

## Build the portable core only

```powershell
cmake -S . -B build -G "Visual Studio 17 2022" -A x64
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
python -m unittest discover -s tests/python -v
```

## License

Engine source: MIT. Upstream inference code and model weights retain their respective licenses. Model licenses are independent from the engine's MIT license.
