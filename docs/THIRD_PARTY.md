# Third-party components and model licensing

Milestone 0 has no third-party runtime dependencies.

Planned inference candidate:
- **depth-anything.cpp:** https://github.com/localai-org/depth-anything.cpp
- Re-check the exact upstream revision and submodules before integration.
- Depth Anything 3 checkpoints have model-specific licenses. The DA3-SMALL model card currently lists Apache-2.0; other checkpoints may have different terms. Never infer model licensing from the engine license.
- Model files are not committed. Download approved weights separately and record model provenance at runtime.

Planned mobile capability:
- **ARCore Depth / Raw Depth:** optional Android capture capability. Check device support at runtime; not every ARCore-compatible phone supports it.
