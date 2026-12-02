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
│   ├── include/
│   │   ├── joint.h
│   │   ├── urdf_parser.h
|   |   └── urdf_scanner.h
│   └── src/
│       ├── joint.cpp
│       ├── urdf_parser.cpp
|       ├── urdf_scanner.cpp    # 新增 C++ 侧扫描文件夹功能
│       └── bindings.cpp        # pybind11 绑定
├── python/
│   ├── generate.py             # argparse 入口
│   ├── pipeline.py             # 调度逻辑
│   ├── io_utils.py             # json + pathlib
|   ├── batch_process.py        # 新增批量扫描功能
│   └── src/
│       ├── sim/scene.py        # 加载真实场景配置的领域库
│       └── randomizer/randomization.py  # 加载域随机化的领域库
├── configs/
│   └── scenes.yaml
├── test_sample                 # 样本数据
└── requirements.in
```