#include "hc3d/core/point_cloud.hpp"
#include <cmath>
#include <sstream>
namespace hc3d {
ValidationResult validate_point_cloud(const PointCloud& cloud) {
 ValidationResult result;
 for (const auto& point : cloud.points) {
  if (!std::isfinite(point.position.x) || !std::isfinite(point.position.y) ||
      !std::isfinite(point.position.z)) ++result.invalid_position_count;
  if (!std::isfinite(point.confidence) || point.confidence < 0.0F ||
      point.confidence > 1.0F) ++result.invalid_confidence_count;
 }
 result.valid = result.invalid_position_count == 0U && result.invalid_confidence_count == 0U;
 if (result.valid) { result.message = "point cloud is valid"; return result; }
 std::ostringstream out;
 out << "invalid point cloud: " << result.invalid_position_count
     << " point(s) have non-finite coordinates and " << result.invalid_confidence_count
     << " point(s) have confidence outside [0, 1]";
 result.message = out.str();
 return result;
}
} // namespace hc3d
