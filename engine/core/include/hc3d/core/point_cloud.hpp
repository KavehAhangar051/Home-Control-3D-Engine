#pragma once
#include <cstddef>
#include <string>
#include <vector>
namespace hc3d {
struct Vec3f { float x{0.0F}; float y{0.0F}; float z{0.0F}; };
struct Rgb8 { unsigned char r{255}; unsigned char g{255}; unsigned char b{255}; };
struct Point { Vec3f position; Rgb8 color; float confidence{1.0F}; };
struct PointCloud { std::vector<Point> points; };
struct ValidationResult {
 bool valid{false}; std::size_t invalid_position_count{0};
 std::size_t invalid_confidence_count{0}; std::string message;
};
ValidationResult validate_point_cloud(const PointCloud& cloud);
} // namespace hc3d
