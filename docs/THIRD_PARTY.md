# Third-party components and model licensing

## Reconstruction runtime

- **depth-anything.cpp:** https://github.com/localai-org/depth-anything.cpp
- Pinned revision: 14f7461d1f704761a038ac9f50dbde8fdb7275e2.
- Upstream engine license: MIT.
- The engine is fetched only when HC3D_ENABLE_DA3_RUNTIME=ON; its ggml submodule is fetched recursively.
- The first model candidate is official depth-anything/DA3-SMALL, whose model card lists Apache-2.0. Check the exact model card again before redistribution. Other DA3 checkpoints may use different licenses.
- Model files are never committed. Download approved weights separately and retain model provenance.

## Video input

- **FFmpeg:** external executable used only to sample frames from video files. It is not bundled by this repository; users install it separately and comply with its build's license.

## Optional mobile capability

- **ARCore Depth / Raw Depth:** not required by the first reconstruction path. If introduced later, detect device support at runtime and retain an RGB-only fallback.
