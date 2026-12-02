# 这是一个CMakeList.txt文件
cmake_minimum_required(VERSION 3.22.1)
project(robot_core LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# 可执行文件/静态库输出到 output/
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR}/../output)
set(CMAKE_ARCHIVE_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR}/../output)

# Python 模块输出到构建目录，避免污染 include 树
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR})
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

# set(SRC ${PROJECT_SOURCE_DIR}/src/*.cpp)

file(GLOB SRC ${PROJECT_SOURCE_DIR}/src/*.cpp)
list(REMOVE_ITEM SRC ${PROJECT_SOURCE_DIR}/src/bindings.cpp)    # 排除 bindings.cpp，它只属于 pybind11 模块

# 找到python和pybind11
find_package(Python REQUIRED COMPONENTS Interpreter Development.Module)
execute_process(
    COMMAND ${Python_EXECUTABLE} -c "import pybind11; print(pybind11.get_cmake_dir())"
    OUTPUT_VARIABLE pybind11_DIR
    OUTPUT_STRIP_TRAILING_WHITESPACE
)
find_package(pybind11 CONFIG REQUIRED)

# myself C++ 核心库
add_library(robot_core STATIC ${SRC})
target_include_directories(robot_core PUBLIC ${PROJECT_SOURCE_DIR}/include/robot_core)

# 生成Python扩展模块 pybind11_add_module(模块名, 源文件)
# 模块名必须和binding.cpp里PYBIND11_MODULE(robot_core_py, m)的第一个参数一致
pybind11_add_module(robot_core_py src/bindings.cpp)

# 链接C++库
target_link_libraries(robot_core_py PRIVATE robot_core)
target_link_libraries(robot_core_py PRIVATE pybind11::module)

# 把生成的.so放到python能import的目录
set_target_properties(robot_core_py PROPERTIES LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR})


# 定义静态库/动态库目标
# add_library(urdf_parser_lib STATIC ${SRC})
# add_library(urdf_parser_lib SHARED ${SRC})

# find_package(Eigen3 REQUIRED NO_MODULE)

# 可执行文件
# add_executable(test ${PROJECT_SOURCE_DIR}/main.cpp)
# target_link_libraries(test PRIVATE urdf_parser_lib)

# add_executable(tests ${PROJECT_SOURCE_DIR}/tests/tests.cpp)
# target_link_libraries(tests PRIVATE urdf_parser_lib)

# target_link_libraries(urdf_parser_lib PUBLIC Eigen3::Eigen)
# install(TARGETS urdf_parser_lib
#     EXPORT urdf_parser_targets
#     ARCHIVE DESTINATION lib
#     LIBRARY DESTINATION lib
#     RUNTIME DESTINATION bin
#     )
# install(DIRECTORY include/ DESTINATION include)