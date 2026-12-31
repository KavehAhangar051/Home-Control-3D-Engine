#include "hc3d/core/ply_writer.hpp"
#include <filesystem>
#include <fstream>
#include <iostream>
#include <iterator>
#include <limits>
#include <string>
namespace {
int failures = 0;
void expect(bool ok, const std::string& label) {
 if (!ok) { ++failures; std::cerr << "[FAIL] " << label << '\n'; }
 else std::cout << "[PASS] " << label << '\n';
}
void test_valid() {
 hc3d::PointCloud c; c.points.push_back({{1,2,3},{1,2,3},0.75F});
 expect(hc3d::validate_point_cloud(c).valid, "accepts finite coordinates and valid confidence");
}
void test_nan() {
 hc3d::PointCloud c;
 c.points.push_back({{std::numeric_limits<float>::quiet_NaN(),0,0},{1,2,3},1});
 auto r=hc3d::validate_point_cloud(c);
 expect(!r.valid && r.invalid_position_count==1U, "rejects NaN coordinates");
}
void test_confidence() {
 hc3d::PointCloud c; c.points.push_back({{0,0,0},{0,0,0},1.1F});
 auto r=hc3d::validate_point_cloud(c);
 expect(!r.valid && r.invalid_confidence_count==1U, "rejects confidence outside [0, 1]");
}
void test_export() {
 hc3d::PointCloud c; c.points.push_back({{1.25F,-2,3.5F},{12,34,56},0.8F});
 auto p=std::filesystem::temp_directory_path()/"hc3d-core-test-output.ply";
 auto r=hc3d::write_ply_ascii(c,p);
 expect(r.success && r.points_written==1U, "exports one-point ASCII PLY");
 std::ifstream in(p); std::string s((std::istreambuf_iterator<char>(in)),{});
 expect(s.find("element vertex 1")!=std::string::npos && s.find("12 34 56")!=std::string::npos,
        "PLY includes count and RGB values");
 std::error_code ec; std::filesystem::remove(p,ec);
}
void test_invalid_no_file() {
 hc3d::PointCloud c; c.points.push_back({{0,0,0},{0,0,0},-0.1F});
 auto p=std::filesystem::temp_directory_path()/"hc3d-invalid-cloud.ply";
 std::error_code ec; std::filesystem::remove(p,ec);
 auto r=hc3d::write_ply_ascii(c,p);
 expect(!r.success && !std::filesystem::exists(p), "invalid cloud creates no output file");
}
}
int main() {
 test_valid(); test_nan(); test_confidence(); test_export(); test_invalid_no_file();
 if (failures) { std::cerr << failures << " test(s) failed\n"; return 1; }
 std::cout << "All core tests passed\n"; return 0;
}
