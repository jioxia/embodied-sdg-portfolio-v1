""" pipeline.py: 调度逻辑-调C++解析器 + Python域随机化，产出episode列表 """
from __future__ import annotations
import sys
from pathlib import Path
from typing import Any

# 让pybind11构建产物（cpp/build下的.so）可导入
_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(_ROOT/"cpp"/"build"))

try:
    import robot_core_py    # pybind11模块 (见bindings.cpp)
    _HAS_CPP = True
except ImportError:
    robot_core_py = None
    _HAS_CPP = False

# 用C++解析URDF；若C++模块不可用则退回空列表（骨架可先跑通）
def load_joints_from_urdf(urdf_path:str | Path) -> list[dict[str, Any]]:
    if not _HAS_CPP:
        return []
    joints = robot_core_py.parse_urdf(str(urdf_path))
    return [{"name":j.name, "type":j.type, "parent":j.parent, "child":j.child}
            for j in joints
        ]
    
# 组装单个episode的占位数据（后续可接src.randomization的域随机化）
def make_episode(episode_id:int, scene_name:str, seed:int, joints:list[dict[str, Any]]) -> dict[str, Any]:
    if seed is None:
        seed = 42
    return {"episode_id":episode_id,
            "scene":scene_name,
            "seed":seed + episode_id,
            "num_joints":len(joints),
            "joints":joints,
            # 占位，可替换为src.randomization.DomainRandomizer().sample()
            "randomization":{"visual":{}, "physics":[], "camera":[]},
            "metadata":{"success":True},
        }
    
# 生成N个episode（核心调度入口）
def build_episodes(scene_name:str, num_episodes:int, seed:int=42, urdf_path:str | Path | None=None,) -> list[dict[str, Any]]:
    joints = load_joints_from_urdf(urdf_path) if urdf_path else []
    return [
        make_episode(i, scene_name, seed, joints)
        for i in range(num_episodes)
    ]