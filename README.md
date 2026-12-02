# Embodied-SDG-Portfolio v1

## 功能

在 embodied-sdg-portfolio 基础上使用 CMake 实现 C++ & Python 联合。

## 如何新增一个工具
- 在 `cpp/include/` 新建头文件，声明函数/类
- 在 `cpp/src/` 新建源文件，实现逻辑
- 在 `cpp/src/binding.cpp` 中加入 pybind11 绑定
    ```cpp
    m.def("new_function", &new_function, "docstring");

## 目录结构

```text
embodied-sdg-portfolio/
├── cpp/
│   ├── CMakeLists.txt
│   ├── include/robot_core/
│   │   ├── joint.h
│   │   └── urdf_parser.h
│   └── src/
│       ├── joint.cpp
│       ├── urdf_parser.cpp
│       └── bindings.cpp        # pybind11 绑定
├── python/
│   ├── generate.py             # argparse 入口
│   ├── pipeline.py             # 调度逻辑
│   ├── io_utils.py             # json + pathlib
│   └── src/
│       ├── sim/scene.py        # 加载真实场景配置的领域库
│       └── randomizer/randomization.py  # 加载域随机化的领域库
├── configs/
│   └── scenes.yaml
├── robot_urdf                  # 样本数据
└── requirements.in
```