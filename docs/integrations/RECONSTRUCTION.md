# Photo/video reconstruction

The first usable reconstruction path is deliberately narrow: a single image or one ordered video becomes a colored GLB point cloud. It is not a watertight mesh, BIM model, or semantic room model.

## Runtime pieces

- depth-anything.cpp is pinned to 14f7461d1f704761a038ac9f50dbde8fdb7275e2 and built as a shared C API library.
- DA3-SMALL is the first model candidate. Its camera-pose-capable head is required for multi-view fusion. Convert the official checkpoint to GGUF using the pinned upstream conversion scripts.
- FFmpeg is required only for video input. Images use the model directly.
- Python 3.10+ runs scripts/reconstruct.py; the script uses only the Python standard library.
- The output is a self-contained glTF 2.0 binary (.glb) with a colored POINTS primitive. The dashboard loads it locally without a server upload.

## Build the inference library (Windows x64)

Install Visual Studio 2022 C++ workload, CMake 3.24+, Git with submodule support, and Python 3.10+. Then run from the repository root:

```powershell
cmake -S . -B build -G "Visual Studio 17 2022" -A x64 -DHC3D_ENABLE_DA3_RUNTIME=ON
cmake --build build --config Release --parallel
```

The option fetches the pinned upstream source and its ggml submodule. CPU is enabled by default. CUDA and Vulkan are deliberately disabled; Vulkan can be evaluated separately on the RX 580 after confirming the Windows driver and Vulkan runtime.

## Prepare the model

Follow the upstream depth-anything.cpp README model conversion instructions for depth-anything/DA3-SMALL, producing a GGUF model. Keep model weights outside Git. The model card's Apache-2.0 terms are separate from the engine's MIT license; re-check them before redistribution.

Locate the built shared library (depthanything.dll on Windows, libdepthanything.so on Linux). The exact output folder depends on the CMake generator and configuration.

## Run reconstruction

Still image:

```powershell
python scripts/reconstruct.py --input .\room.jpg --model .\models\da3-small.gguf --engine .\path\to\depthanything.dll --output .\output\room.glb
```

Video (FFmpeg must be on PATH):

```powershell
python scripts/reconstruct.py --input .\room.mp4 --model .\models\da3-small.gguf --engine .\path\to\depthanything.dll --output .\output\room.glb --fps 0.5 --max-frames 80
```

The video path samples frames, then runs the upstream multi-view API for short clips or streaming fusion API for longer clips. The streaming path uses overlapping windows, loop closure, ICP seam refinement, and scene-relative TSDF fusion (default voxel edge: 0.4% of the reconstructed bounds diagonal; truncation: four voxels). This avoids applying metre-sized voxels to a relative-scale DA3-SMALL reconstruction. Processing is local. The default cap is 80 frames and 400,000 output points to bound memory use.

## Limitations

- One photo produces a single-view point cloud with missing/occluded surfaces; it cannot infer unseen parts of a room.
- Video quality depends on slow movement, visual overlap, sharp frames, and coverage of the room. Avoid fast pans and moving people.
- The exported scene declares metricScale=false; do not use it for accurate measurements or device placement until calibrated.
- Point-cloud GLB is renderable in a glTF viewer, but it is not a textured polygon mesh.
- Model weights are not downloaded automatically and are never checked into the repository.

## Dashboard handoff

Switch the dashboard to نمای سه‌بعدی and choose مدل سه‌بعدی خانه. Import the generated .glb file. The viewer reads the file in-browser; it does not upload the scan. Scene persistence and device anchors are later additions and must be explicitly saved by the user.
