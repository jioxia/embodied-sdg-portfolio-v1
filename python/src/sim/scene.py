""" 
    场景配置管理系统：
    定义场景的数据结构，提供一个加载函数。不接真实仿真器，用纯python数据结构模拟
"""
from dataclasses import dataclass, field
import numpy as np
import copy

# 定义SceneConfig数据类，包含机器人型号、物体位姿、相机参数。
@dataclass
class CameraConfig:
    width:int = 640
    height:int = 480
    fov:float = 60.0
    position:tuple = (1.0, 1.0, 1.0)
    
@dataclass
class ObjectConfig:
    name:str
    position:tuple = (0.0, 0.0, 0.0)
    rotation:tuple = (0.0, 0.0, 0.0, 1.0)   # 四元数
    scale:tuple = (1.0, 1.0, 1.0)

@dataclass
class SceneConfig:
    name:str
    robot_model:str = "panda"
    objects:list = field(default_factory=list)
    camera:CameraConfig = field(default_factory=CameraConfig)
    description:str = ""

SCENE_REGISTRY = {
    "pick_cube":SceneConfig(
        name="pick_cube",
        robot_model="panda",
        # 坐标单位: 米(m)；坐标系: 机器人基座系；桌面平面: z=0
        objects=[ObjectConfig(name="cube", position=(0.5, 0.0, 0.02))], 
        description="单方块抓取任务"
    ),
    "stack_blocks":SceneConfig(
        name="stack_blocks",
        robot_model="panda",
        objects=[
            ObjectConfig(name="block_a", position=(0.4, 0.0, 0.02)),    # 方块假设边长 4cm，故 z=半高=0.02
            ObjectConfig(name="block_b", position=(0.4, 0.2, 0.02)),
        ],
        description="双方块堆叠任务"
    ),
}

# 提供load_scene(name)函数，根据名字返回预置配置。
def load_scene(name:str) -> SceneConfig:
    if name not in SCENE_REGISTRY:
        raise ValueError(f"未知场景:{name}, 可用:{list(SCENE_REGISTRY)}")
    return copy.deepcopy(SCENE_REGISTRY[name])

# 提供list_scenes()列出可用场景。
def list_scenes() -> list:
    return list(SCENE_REGISTRY.keys())
    







