add_executable(hc3d main.cpp)
target_link_libraries(hc3d PRIVATE hc3d::core)
target_compile_features(hc3d PRIVATE cxx_std_17)
target_include_directories(hc3d PRIVATE ${CMAKE_BINARY_DIR}/generated)
