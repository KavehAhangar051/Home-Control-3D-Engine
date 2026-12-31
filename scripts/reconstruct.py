#!/usr/bin/env python3
"""Create a dashboard-ready GLB point cloud from one photo or a video."""
from __future__ import annotations

import argparse
import ctypes
import json
import math
import os
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Sequence

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tif", ".tiff"}
VIDEO_SUFFIXES = {".mp4", ".mov", ".mkv", ".avi", ".webm", ".m4v"}
_DLL_DIRECTORY_HANDLES: list[object] = []


def _align4(data: bytes) -> bytes:
    return data + b"\0" * ((-len(data)) % 4)


def build_point_cloud_glb(positions: Sequence[float], colors: Sequence[int], output: Path) -> int:
    """Write positions and RGB values as a glTF 2.0 POINTS primitive."""
    if not positions or len(positions) % 3:
        raise ValueError("point positions must contain one or more XYZ triples")
    count = len(positions) // 3
    if len(colors) != count * 3:
        raise ValueError("each point must have exactly one RGB color")

    finite_positions = [float(value) for value in positions]
    if not all(math.isfinite(value) for value in finite_positions):
        raise ValueError("point positions must be finite")
    rgb = bytes(max(0, min(255, int(value))) for value in colors)
    position_bytes = _align4(struct.pack(f"<{len(finite_positions)}f", *finite_positions))
    color_offset = len(position_bytes)
    binary = _align4(position_bytes + rgb)

    triples = list(zip(finite_positions[0::3], finite_positions[1::3], finite_positions[2::3]))
    minimum = [min(point[axis] for point in triples) for axis in range(3)]
    maximum = [max(point[axis] for point in triples) for axis in range(3)]
    document = {
        "asset": {"version": "2.0", "generator": "Home-Control 3D Engine"},
        "scene": 0,
        "scenes": [{"nodes": [0]}],
        "nodes": [{"mesh": 0, "name": "Reconstructed point cloud"}],
        "meshes": [{"primitives": [{"attributes": {"POSITION": 0, "COLOR_0": 1}, "mode": 0}]}],
        "buffers": [{"byteLength": len(binary)}],
        "bufferViews": [
            {"buffer": 0, "byteOffset": 0, "byteLength": len(position_bytes), "target": 34962},
            {"buffer": 0, "byteOffset": color_offset, "byteLength": len(rgb), "target": 34962},
        ],
        "accessors": [
            {"bufferView": 0, "componentType": 5126, "count": count, "type": "VEC3", "min": minimum, "max": maximum},
            {"bufferView": 1, "componentType": 5121, "normalized": True, "count": count, "type": "VEC3"},
        ],
        "extras": {"pointCount": count, "representation": "point-cloud", "metricScale": False},
    }
    json_payload = json.dumps(document, separators=(",", ":")).encode("utf-8")
    json_chunk = json_payload + b" " * ((-len(json_payload)) % 4)
    total_length = 12 + 8 + len(json_chunk) + 8 + len(binary)
    glb = struct.pack("<4sII", b"glTF", 2, total_length)
    glb += struct.pack("<I4s", len(json_chunk), b"JSON") + json_chunk
    glb += struct.pack("<I4s", len(binary), b"BIN\0") + binary

    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix(output.suffix + ".tmp")
    temporary.write_bytes(glb)
    temporary.replace(output)
    return count


def _load_library(path: Path) -> ctypes.CDLL:
    resolved_path = path.resolve()
    if hasattr(os, "add_dll_directory"):
        _DLL_DIRECTORY_HANDLES.append(os.add_dll_directory(str(resolved_path.parent)))
    library = ctypes.CDLL(str(resolved_path))
    library.da_capi_abi_version.restype = ctypes.c_int
    abi = library.da_capi_abi_version()
    if abi < 10:
        raise RuntimeError(f"depth-anything.cpp ABI {abi} is too old; ABI 10 or newer is required")

    library.da_capi_load.argtypes = [ctypes.c_char_p, ctypes.c_int]
    library.da_capi_load.restype = ctypes.c_void_p
    library.da_capi_free.argtypes = [ctypes.c_void_p]
    library.da_capi_points.argtypes = [
        ctypes.c_void_p, ctypes.c_char_p, ctypes.c_float,
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.POINTER(ctypes.c_float)),
        ctypes.POINTER(ctypes.POINTER(ctypes.c_ubyte)),
    ]
    library.da_capi_points.restype = ctypes.c_int
    library.da_capi_points_multi.argtypes = [
        ctypes.c_void_p, ctypes.POINTER(ctypes.c_char_p), ctypes.c_int,
        ctypes.c_double, ctypes.c_float, ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.POINTER(ctypes.c_float)),
        ctypes.POINTER(ctypes.POINTER(ctypes.c_ubyte)), ctypes.POINTER(ctypes.POINTER(ctypes.c_float)),
    ]
    library.da_capi_points_multi.restype = ctypes.c_int
    library.da_capi_set_fuse_params.argtypes = [ctypes.c_void_p, ctypes.c_double, ctypes.c_double]
    library.da_capi_set_fuse_params.restype = None
    library.da_capi_points_stream.argtypes = [
        ctypes.c_void_p, ctypes.POINTER(ctypes.c_char_p), ctypes.c_int,
        ctypes.c_int, ctypes.c_int, ctypes.c_double, ctypes.c_float, ctypes.c_int,
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_double,
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.POINTER(ctypes.c_float)), ctypes.POINTER(ctypes.POINTER(ctypes.c_ubyte)),
        ctypes.POINTER(ctypes.POINTER(ctypes.c_float)),
    ]
    library.da_capi_points_stream.restype = ctypes.c_int
    library.da_capi_free_floats.argtypes = [ctypes.POINTER(ctypes.c_float)]
    library.da_capi_free_bytes.argtypes = [ctypes.POINTER(ctypes.c_ubyte)]
    library.da_capi_last_error.argtypes = [ctypes.c_void_p]
    library.da_capi_last_error.restype = ctypes.c_char_p
    return library


def _sample_video(video: Path, ffmpeg: str, fps: float, max_frames: int, directory: Path) -> list[Path]:
    executable = shutil.which(ffmpeg) if not Path(ffmpeg).is_file() else ffmpeg
    if not executable:
        raise RuntimeError("FFmpeg was not found. Install FFmpeg or pass --ffmpeg <path>.")
    pattern = directory / "frame-%05d.jpg"
    command = [
        str(executable), "-hide_banner", "-loglevel", "error", "-i", str(video),
        "-vf", f"fps={fps},scale='min(1600,iw)':-2", "-frames:v", str(max_frames),
        "-q:v", "2", str(pattern),
    ]
    subprocess.run(command, check=True, capture_output=True, text=True)
    frames = sorted(directory.glob("frame-*.jpg"))
    if not frames:
        raise RuntimeError("FFmpeg could not extract any frames from the video")
    return frames


def _select_point_indices(point_count: int, point_budget: int) -> range:
    if point_budget <= 0:
        return range(point_count)
    stride = max(1, math.ceil(point_count / point_budget))
    return range(0, point_count, stride)


def _copy_cloud(library: ctypes.CDLL, context: int, frames: list[Path], args: argparse.Namespace) -> tuple[list[float], list[int]]:
    point_count = ctypes.c_int()
    xyz = ctypes.POINTER(ctypes.c_float)()
    rgb = ctypes.POINTER(ctypes.c_ubyte)()
    radii = ctypes.POINTER(ctypes.c_float)()
    try:
        if len(frames) == 1:
            status = library.da_capi_points(
                context, os.fsencode(frames[0]), ctypes.c_float(args.confidence),
                ctypes.byref(point_count), ctypes.byref(xyz), ctypes.byref(rgb),
            )
        else:
            paths = (ctypes.c_char_p * len(frames))(*(os.fsencode(path) for path in frames))
            counts = (ctypes.c_int * len(frames))()
            if len(frames) <= args.chunk_size:
                status = library.da_capi_points_multi(
                    context, paths, len(frames), args.confidence_percentile,
                    ctypes.c_float(args.point_size), ctypes.byref(point_count), counts,
                    ctypes.byref(xyz), ctypes.byref(rgb), ctypes.byref(radii),
                )
            else:
                library.da_capi_set_fuse_params(context, args.voxel_fraction, 4.0)
                status = library.da_capi_points_stream(
                    context, paths, len(frames), args.chunk_size, args.overlap,
                    args.confidence_percentile, ctypes.c_float(args.point_size), args.point_budget,
                    1, 1, 1, 0, 0.0, ctypes.byref(point_count), counts,
                    ctypes.byref(xyz), ctypes.byref(rgb), ctypes.byref(radii),
                )
        if status != 0:
            detail = library.da_capi_last_error(context)
            raise RuntimeError(detail.decode("utf-8", "replace") if detail else "Depth inference failed")
        count = point_count.value
        if count <= 0 or not xyz or not rgb:
            raise RuntimeError("The model returned an empty point cloud")
        selected = _select_point_indices(count, args.point_budget)
        positions = [xyz[index * 3 + axis] for index in selected for axis in range(3)]
        colors = [rgb[index * 3 + axis] for index in selected for axis in range(3)]
        return positions, colors
    finally:
        if xyz:
            library.da_capi_free_floats(xyz)
        if rgb:
            library.da_capi_free_bytes(rgb)
        if radii:
            library.da_capi_free_floats(radii)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Reconstruct a GLB point cloud from one photo or a video.")
    parser.add_argument("--input", required=True, type=Path, help="Source image or video")
    parser.add_argument("--model", required=True, type=Path, help="Depth Anything 3 GGUF model")
    parser.add_argument("--engine", required=True, type=Path, help="depth-anything.cpp shared library (DLL/SO)")
    parser.add_argument("--output", required=True, type=Path, help="Destination .glb file")
    parser.add_argument("--threads", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    parser.add_argument("--ffmpeg", default="ffmpeg", help="FFmpeg executable for video input")
    parser.add_argument("--fps", type=float, default=0.5, help="Video sampling rate")
    parser.add_argument("--max-frames", type=int, default=80)
    parser.add_argument("--confidence", type=float, default=1.0, help="Single-image confidence threshold")
    parser.add_argument("--confidence-percentile", type=float, default=60.0)
    parser.add_argument("--chunk-size", type=int, default=12)
    parser.add_argument("--overlap", type=int, default=3)
    parser.add_argument("--point-size", type=float, default=1.0)
    parser.add_argument("--point-budget", type=int, default=400_000)
    parser.add_argument("--voxel-fraction", type=float, default=0.004, help="TSDF voxel edge as a fraction of scene bounds")
    args = parser.parse_args()
    if args.threads < 1 or not math.isfinite(args.fps) or args.fps <= 0 or args.max_frames < 1:
        parser.error("threads, fps, and max-frames must be positive")
    if not 0 <= args.confidence_percentile <= 100:
        parser.error("confidence-percentile must be between 0 and 100")
    if not math.isfinite(args.point_size) or args.point_size <= 0:
        parser.error("point-size must be positive")
    if args.chunk_size < 2 or not 0 <= args.overlap < args.chunk_size:
        parser.error("overlap must be non-negative and smaller than chunk-size")
    if args.point_budget < 0:
        parser.error("point-budget cannot be negative")
    if not math.isfinite(args.voxel_fraction) or not 0 < args.voxel_fraction <= 0.05:
        parser.error("voxel-fraction must be finite and in (0, 0.05]")
    return args


def main() -> int:
    args = parse_args()
    source = args.input.resolve()
    if not source.is_file():
        raise RuntimeError(f"Input file does not exist: {source}")
    if not args.model.is_file() or not args.engine.is_file():
        raise RuntimeError("The GGUF model and depth-anything.cpp shared library must both exist")
    if args.output.suffix.lower() != ".glb":
        raise RuntimeError("Output file must use the .glb extension")
    suffix = source.suffix.lower()
    if suffix not in IMAGE_SUFFIXES | VIDEO_SUFFIXES:
        raise RuntimeError(f"Unsupported input format: {suffix}")

    with tempfile.TemporaryDirectory(prefix="hc3d-frames-") as temporary:
        frames = [source] if suffix in IMAGE_SUFFIXES else _sample_video(
            source, args.ffmpeg, args.fps, args.max_frames, Path(temporary)
        )
        library = _load_library(args.engine.resolve())
        context = library.da_capi_load(os.fsencode(args.model.resolve()), args.threads)
        if not context:
            raise RuntimeError("Could not load the DA3 model; check the model file and engine build")
        try:
            positions, colors = _copy_cloud(library, context, frames, args)
        finally:
            library.da_capi_free(context)
        count = build_point_cloud_glb(positions, colors, args.output.resolve())
    print(json.dumps({"success": True, "output": str(args.output.resolve()), "points": count, "frames": len(frames), "representation": "point-cloud", "metric_scale": False}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError) as error:
        print(f"hc3d reconstruct: {error}", file=sys.stderr)
        raise SystemExit(1)
