"""
    域随机化：
    根据基础配置，为每个episode采样一组随机化参数（光照、摩擦、相机噪声等）。
    支持固定种子复现。
"""
import numpy as np
from dataclasses import dataclass

# 定义RandomizationRange表示一个参数的取值范围。（参数容器，封装区间）
@dataclass
class RandomizationRange:
    # 区间校验
    def __post_init__(self):
        if self.low > self.high:
            raise ValueError(f"low({self.low})不能大于high({self.high})") 
    # 单参数取值范围
    low:float
    high:float

    # rng：由外部传入而非自建，所有采样共享同一个生成器
    def sample(self, rng:np.random.Generator) -> float:
        return float(rng.uniform(self.low, self.high))

# 定义DomainRandomizer类，构造时传入随机种子。（采样器，固定种子统一驱动三组参数采样）
class DomainRandomizer:
    # 构造 + 定义三组随机化范围
    def __init__(self, seed:int = 42):
        # 默认种子
        self.rng = np.random.default_rng(seed)
        self.visual_ranges = {
            "light_intensity":RandomizationRange(0.5, 2.0), # 光照强度倍数。1.0 为基准。0.5 = 半暗，2.0 = 强光
            "light_temperature":RandomizationRange(3000, 8000), #色温。3000K≈暖黄（钨丝灯），5500K≈日光，8000K≈冷蓝
            "background_brightness":RandomizationRange(0.3, 1.0),   # 背景亮度。1.0 纯白、0.3 偏暗。0.3 下限防过暗导致特征丢失
        }
        self.physics_ranges = {
            "friction":RandomizationRange(0.2, 1.2),    # 摩擦系数（无量纲）。0.2 很滑（冰面/塑料），1.2 很涩（橡胶）；典型桌面约 0.5–0.8
            "mass_scale":RandomizationRange(0.8, 1.5),  # 质量缩放倍数。1.0 为原始质量。物体质量在 80%–150% 间变化
            "restitution":RandomizationRange(0.0, 0.3), # 恢复系数（弹性）。0 = 完全非弹性（落地不弹），1 = 完全弹性（理想弹球）。0.3 = 轻微反弹
        }
        self.camera_ranges = {
            "noise_std":RandomizationRange(0.0, 0.05),  # 图像噪声标准差。（通常作用于归一化到 [0,1] 的像素，即最大 5% 噪声）。0 = 无噪，0.05 = 明显噪点
            "exposure_jitter":RandomizationRange(-0.2, 0.2),    # 曝光抖动。（通常是对数/档位偏移，±0.2 档）。负=偏暗，正=偏亮
        }
        
    # 根据sample()方法，返回一个包含视觉、物理、相机参数的字典。   
    def sample(self) -> dict:
        # 返回嵌套字典，三组参数各一个子字典
        return {
            "visual":{k: v.sample(self.rng) for k, v in self.visual_ranges.items()},
            "physics":{k: v.sample(self.rng) for k, v in self.physics_ranges.items()},
            "camera":{k: v.sample(self.rng) for k, v in self.camera_ranges.items()},
        }
    
    # 批量采样生成
    # def sample_episodes(self, num_episodes:int) -> list:
        # return [self.sample() for _ in range(num_episodes)]
        
    # 独立可复现episode
    def sample_episodes(self, num_episodes:int, base_seed = 42) -> list[dict]:
        return [DomainRandomizer(base_seed + i).sample() for i in range(num_episodes)]
