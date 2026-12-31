#include "hc3d/core/ply_writer.hpp"
#include "hc3d/version.hpp"
#include <cstdlib>
#include <iostream>
#include <string>
namespace {
void usage() {
 std::cout << "Home-Control 3D Engine " << HC3D_VERSION << "\nUsage:\n"
           << "  hc3d doctor\n  hc3d demo-ply <output.ply>\n  hc3d help\n";
}
hc3d::PointCloud demo_cloud() {
 hc3d::PointCloud c;
 c.points = {{{0,0,0},{230,80,70},1.0F},{{1,0,0},{80,190,110},0.98F},
             {{0,1,0},{80,120,230},0.95F},{{0,0,1},{230,190,70},0.90F}};
 return c;
}
}
int main(int argc, char** argv) {
 if (argc < 2) { usage(); return EXIT_FAILURE; }
 const std::string cmd = argv[1];
 if (cmd == "help" || cmd == "--help" || cmd == "-h") { usage(); return EXIT_SUCCESS; }
 if (cmd == "doctor") {
  std::cout << "Home-Control 3D Engine " << HC3D_VERSION << '\n'
            << "Platform: " << HC3D_PLATFORM << '\n'
            << "Geometry core: available\n";
#ifdef HC3D_HAS_DA3_RUNTIME
  std::cout << "Depth inference: pinned DA3 C API runtime built\n";
#else
  std::cout << "Depth inference: not built (configure -DHC3D_ENABLE_DA3_RUNTIME=ON)\n";
#endif
  std::cout << "GPU backend: not enabled by default (CPU baseline)\n"
            << "Local-only architecture: enabled\n";
  return EXIT_SUCCESS;
 }
  std::cout << "Home-Control 3D Engine " << HC3D_VERSION << '\n'
            << "Platform: " << HC3D_PLATFORM << '\n'
            << "Geometry core: available\nDepth inference: not configured (planned adapter)\n"
            << "GPU backend: not configured (CPU-safe foundation)\nLocal-only architecture: enabled\n";
  return EXIT_SUCCESS;
 }
 if (cmd == "demo-ply") {
  if (argc != 3) { std::cerr << "demo-ply requires an output path\n"; return EXIT_FAILURE; }
  const auto result = hc3d::write_ply_ascii(demo_cloud(), argv[2]);
  if (!result.success) { std::cerr << result.message << '\n'; return EXIT_FAILURE; }
  std::cout << result.message << ": " << result.points_written << " points -> " << argv[2] << '\n';
  return EXIT_SUCCESS;
 }
 std::cerr << "Unknown command: " << cmd << '\n'; usage(); return EXIT_FAILURE;
}
