# Embodied SDG Portfolio V1
CPP + Pychon 实现具身智能合成数据生成
# 功能
实现SDG 管线里 Python + C++ 的典型协作
# 目录结构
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
│   └── io_utils.py             # json + pathlib
├── configs/
│   └── scenes.yaml
├── outputs/
└── requirements.in

