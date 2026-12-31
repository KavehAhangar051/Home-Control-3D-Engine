#pragma once
#include "hc3d/core/point_cloud.hpp"
#include <filesystem>
#include <string>
namespace hc3d {
struct ExportResult { bool success{false}; std::string message; std::size_t points_written{0}; };
ExportResult write_ply_ascii(const PointCloud& cloud, const std::filesystem::path& output_path);
} // namespace hc3d
