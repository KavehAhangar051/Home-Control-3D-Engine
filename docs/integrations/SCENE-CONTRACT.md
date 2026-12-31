# Dashboard scene contract v1

The reconstruction engine exports a standard glTF 2.0 binary file (.glb). The root scene contains one node and one point-cloud primitive with:

- POSITION: float32 XYZ coordinates in the model's OpenCV-derived world frame.
- COLOR_0: normalized unsigned-byte RGB values.
- extras.pointCount: number of emitted points.
- extras.representation: point-cloud.
- extras.metricScale: false until an absolute scale/calibration path is validated.

The dashboard must treat coordinates as visualization-only when metricScale is false. It may display, rotate, pan, zoom, and inspect the scene, but must not claim physical dimensions or use coordinates to actuate hardware. A future version can add a scene manifest and stable device anchors without changing the GLB payload.
