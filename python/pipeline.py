""" pipeline.py: 调度逻辑-调C++解析器 + Python域随机化，产出episode列表 """
from __future__ import annotations
import sys
from pathlib import Path
from typing import Any

# 让pybind11构建产物（cpp/build下的.so）可导入
_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(_ROOT / "cpp" / "build"))


""" C++ 模块 """
try:
    import robot_core_py    # pybind11模块 (见bindings.cpp)
    _HAS_CPP = True
except ImportError:
    robot_core_py = None
    _HAS_CPP = False


""" Python 领域库 """
from src.randomization.domain_randomizer import DomainRandomizer
from src.sim.scene import load_scene 

# 用C++解析URDF；若C++模块不可用则退回空列表（骨架可先跑通）
def load_joints_from_urdf(urdf_path:str | Path) -> list[dict[str, Any]]:
    if not _HAS_CPP:
        return []
    joints = robot_core_py.parse_urdf(str(urdf_path))
    return [{"name":j.name, "type":j.type, "parent":j.parent, "child":j.child}
            for j in joints
        ]
    
# 组装单个episode的占位数据（后续可接src.randomization的域随机化）
def make_episode(episode_id:int, scene_name:str, joints:list[dict[str, Any]], seed:int=42, randomizer=None) -> dict[str, Any]:
    # 每个 episode 用 seed+id 派生独立随机化(可复现且解耦)
    rng = randomizer if randomizer is not None else DomainRandomizer(seed=seed + episode_id)

    scene = load_scene(scene_name)  
    # if seed is None:
    #     seed = 42
    return {"episode_id":episode_id,
            "scene":scene.name,  
            "robot_model":scene.robot_model, # 从场景配置中获得
            "description":scene.description,    # <- 中文描述
            "objects":[obj.name for obj in scene.objects],  # 物体列表
            "seed":seed + episode_id,
            "num_joints":len(joints),
            "joints":joints,
            # 占位，可替换为src.randomization.DomainRandomizer().sample()
            # "randomization":{"visual":{}, "physics":[], "camera":[]},
            "randomization":rng.sample(),  # <- 真实采样 -> {"visual":{...}, "physics":{...}, "camera":{...}}
            "metadata":{"success":True},
        }
    
# 生成N个episode（核心调度入口）
def build_episodes(scene_name:str, num_episodes:int, seed:int=42, urdf_path:str | Path | None=None,) -> list[dict[str, Any]]:
    joints = load_joints_from_urdf(urdf_path) if urdf_path else []
    return [
        make_episode(i, scene_name, joints, seed)   # 每个 episode 独立 rng
        for i in range(num_episodes)
    ]