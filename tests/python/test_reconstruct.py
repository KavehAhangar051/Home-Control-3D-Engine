import json
import struct
import tempfile
import unittest
from pathlib import Path

from scripts.reconstruct import build_point_cloud_glb, _select_point_indices


class GlbWriterTests(unittest.TestCase):
    def test_writes_valid_glb_header_and_point_count(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "room.glb"
            count = build_point_cloud_glb([0, 1, 2, 3, 4, 5], [255, 0, 0, 0, 255, 0], output)
            data = output.read_bytes()
            magic, version, length = struct.unpack_from("<4sII", data)
            json_length, chunk_type = struct.unpack_from("<I4s", data, 12)
            document = json.loads(data[20:20 + json_length].decode("utf-8"))
            self.assertEqual(count, 2)
            self.assertEqual((magic, version, length), (b"glTF", 2, len(data)))
            self.assertEqual(chunk_type, b"JSON")
            self.assertEqual(document["extras"]["pointCount"], 2)
            self.assertEqual(document["meshes"][0]["primitives"][0]["mode"], 0)

    def test_point_budget_uses_deterministic_stride(self):
        self.assertEqual(list(_select_point_indices(10, 3)), [0, 4, 8])
        self.assertEqual(list(_select_point_indices(10, 0)), list(range(10)))

    def test_rejects_mismatched_color_count(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                build_point_cloud_glb([0, 1, 2], [255, 0], Path(directory) / "bad.glb")

    def test_rejects_non_finite_positions(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                build_point_cloud_glb([float("nan"), 0, 0], [1, 2, 3], Path(directory) / "bad.glb")


if __name__ == "__main__":
    unittest.main()
