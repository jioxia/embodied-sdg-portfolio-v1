""" generate.py: 调度脚本 -- argparse + pathlib + json"""
from __future__ import annotations
import argparse
import logging
import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parent.parent

# 允许python python/generate.py直接运行
sys.path.append(str(_ROOT))

from io_utils import save_episodes, ensure_dir
from pipeline import build_episodes
from src.sim.scene import list_scenes, load_scene # 领域库

# 与src/sim/scene.py的注册表保持一致
SCENE_CHOICES = list_scenes()

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Embodied SDG - 生成episode数据集(argparse + pathlib + json)",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "--scene", default="pick_cube", choices=SCENE_CHOICES, help="场景名",
    )
    parser.add_argument(
        "--num-episodes", type=int, default=5, help="episode数量",
    )
    parser.add_argument(
        "--output", default="outputs", type=Path, help="输出目录",
    )
    parser.add_argument(
        "--seed", default=42, type=int, help="随机种子",
    )
    parser.add_argument(
        "--urdf", type=Path, default=None, help="可选, URDF文件路径(有C++文件模块时解析joints)",
    )
    return parser.parse_args()



def main() -> int:
    args = parse_args()
    
    if args.num_episodes <= 0:
        logging.error("--num-episodes必须为正整数")
        return 2
    
    output_dir:Path = ensure_dir(args.output)
    
    try:
        episodes = build_episodes(
            scene_name=args.scene,
            num_episodes=args.num_episodes,
            seed=args.seed,
            urdf_path=args.urdf,
        )
        written = save_episodes(episodes, output_dir)
    except OSError as e:
        logging.exception(f"写文件失败:{e}")
        return 1
    except Exception as e:
        logging.exception(f"生成失败:{e}")
        return 1
    
    print(f"已生成{len(written)}个episode到{output_dir.resolve()}")
    for p in written[:3]:
        print(f"    - {p.name}")
    if len(written) > 3:
        print(f"  ...共{len(written)}个文件")
        return 0
     
if __name__ == "__main__":
    sys.exit(main())
    
    

""" embodied-sdg-portfolio/src/pipeline/generate.py"""
# import numpy as np
# from src.sim.scene import load_scene
# from src.randomization.domain_randomizer import DomainRandomizer
# import json

# def generate_episode(scene_name:str, randomizer:DomainRandomizer, episode_id:int, num_steps:int = 50) -> dict:
#     # 加载场景
#     scene = load_scene(scene_name)
#     # 采样随机化参数
#     randomization = randomizer.sample()
#     rng = randomizer.rng
    
#     # 模拟轨迹：关节角正弦序列
#     t = np.linspace(0, 2 * np.pi, num_steps)    # 完整正弦周期，均匀取50个时间点
#     trajectory = np.stack([
#         # 基础正弦叠加高斯噪声，模拟真实运动
#         # 0.5 * np.sin(t + i * 0.3) + np.random.normal(0, 0.02, num_steps)    # np.random.normal(旧式全局随机),隐患：不受控，部分不可复现
#         0.5 * np.sin(t + i*3) + rng.normal(0, 0.02, num_steps)  # 改进
#         for i in range(7)   # 7个关节，对应7自由度机械臂，如Panda的7关节
#     ], axis=1)  # (num_steps, 7)
    
#     # 组装返回字典
#     return {
#         "episode_id":episode_id,    # 当前episode编号
#         "scene":scene.name, # 场景名(来自SceneConfig.name)
#         "robot_model":scene.robot_model,
#         "num_steps":num_steps,  # 轨迹长度
#         "randomization":randomization,  # 本次采样的视觉/物理/相机参数
#         "trajectory":trajectory.tolist(),   # (num_steps, 7)的关节角轨迹，JSON里是嵌套list
#         "metadata":{    
#             # "success":bool(np.random.rand() > 0.2), # 占位成功标记，不是真实仿真结果
#             "success":bool(rng.random() > 0.2),
#             "objects":[obj.name for obj in scene.objects]   # 场景中物体名列表
#         }
#     }
    
# def generate_dataset(scene_name:str, num_episodes:int, output_dir:str, seed:int = 42) -> Path:
#     output_path = Path(output_dir)
#     output_path.mkdir(parents=True, exist_ok=True)
#     randomizer = DomainRandomizer(seed=seed)
    
#     for i in range(num_episodes):
#         episode = generate_episode(scene_name, randomizer, i)
#         file_path = output_path / f"episode_{i:04d}.json"
#         with open(file_path, "w", encoding="utf-8") as f:
#             json.dump(episode, f, indent=2, ensure_ascii=False)
            
#     return output_path