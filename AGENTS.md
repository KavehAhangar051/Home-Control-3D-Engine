# Repository instructions
- Keep the core portable C++17. Windows x64 is primary; Linux CI checks portability.
- Keep processing local by default. Never add telemetry, cloud upload, or remote inference without an explicit decision.
- Never commit real scans, home photos/videos, depth maps, model weights, secrets, or personal location data.
- Keep third-party inference behind an adapter. Check provenance and license before copying upstream code.
- Model licenses are independent from engine/dependency licenses; record model identity and license in runtime metadata.
- Add tests for behavior changes. Use CMake/CTest and never claim tests passed unless run.
- Preserve compatibility for versioned scan formats.
- Do not require CUDA. CPU remains supported; Vulkan is opt-in until verified on target hardware.
- Work directly on main; do not create branches or pull requests.
