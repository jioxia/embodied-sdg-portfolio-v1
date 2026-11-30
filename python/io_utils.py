""" io_utils.py: 目录创建 + JSON读写(pathlib + json组合) """
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

# 创建目录（幂等），返回Path对象
def ensure_dir(path:str | Path) -> Path:
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p

# 填充文件名，保证按名排序，即按episode顺序
def episode_filename(episode_id:int) -> str:
    return f"episode_{episode_id:04d}.json"

# 把任意可JSON序列化对象写入文件，返回绝对路径
def save_json(data:Any, file_path:str | Path, *, indent:int=2) -> Path:
    p = Path(file_path)
    ensure_dir(p.parent)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)
    return p.resolve()

# 读JSON
def load_json(file_path:str | Path) -> Any:
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)
    
# 批量保存episode，返回写入的绝对路径列表
def save_episodes(episodes:list[dict], output_dir:str | Path) -> list[Path]:
    out = ensure_dir(output_dir)
    written:list[Path] = []
    for ep in episodes:
        fp = out / episode_filename(int(ep["episode_id"]))
        written.append(save_json(ep, fp))
    return written