# Embodied-SDG-Portfolio v1

## 功能

在 embodied-sdg-portfolio 基础上使用 CMake 实现 C++ & Python 联合。

## 目录结构
embodied-sdg-portfolio/
├── cpp/
|   |
│   ├── CMakeLists.txt
|   |
│   ├── include/robot_core/
|   |   |
│   │   ├── joint.h
|   |   | 
│   │   └── urdf_parser.h
|   |
│   └── src/
|       |
│       ├── joint.cpp
|       |
│       ├── urdf_parser.cpp
|       |
│       └── bindings.cpp        # pybind11 绑定
|
├── python/
|   |
│   ├── generate.py             # argparse 入口
|   |
│   ├── pipeline.py             # 调度逻辑
|   |
│   └── io_utils.py             # json + pathlib
|   |
|   |__ src/
|       |
|       |__ sim/scene.py        # 加载真实场景配置的领域库
|       |
|       |__ randomizer/randomization.py # 加载域随机化的领域库
|
|
├── configs/
|   |
│   └── scenes.yaml
|
├── outputs/
|
└── requirements.in