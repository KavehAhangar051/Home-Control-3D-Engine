# Windows development setup

## Prerequisites
- Windows 10/11 x64
- Visual Studio 2022 with Desktop development with C++
- CMake 3.24+
- Git

Milestone 0 has no third-party runtime dependency.

## Configure and build
Run from the repository root in PowerShell:
```powershell
cmake -S . -B build -G "Visual Studio 17 2022" -A x64
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
.\build\apps\cli\Release\hc3d.exe doctor
.\build\apps\cli\Release\hc3d.exe demo-ply .\build\demo.ply
```
Open the generated PLY in MeshLab or CloudCompare.

## AMD Radeon RX 580
The first milestone intentionally does not enable a GPU backend. Later Vulkan support will be optional. Verify the installed AMD driver exposes the GPU through Vulkan, ggml enumerates it, the model fits VRAM with headroom, CPU/GPU outputs meet parity thresholds, and long runs do not trigger driver resets or excessive system-memory use. Do not use CUDA for this AMD GPU. CPU remains available.
