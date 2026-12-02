import argparse
from pathlib import Path
import json
from concurrent.futures import ThreadPoolExecutor

# 导入 pybind11 模块
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent / "cpp" / "build"))
import robot_core_py

""" 解析单个 URDF , 返回摘要(Python侧遍历文件) """
def parse_one(urdf_path) -> dict:
    # p = Path(urdf_path)
    urdf_path = Path(urdf_path)
    joints = robot_core_py.parse_urdf(str(urdf_path))
    
    return {
        "file":urdf_path.name,
        "num_joints":len(joints),
        "joint_names":[j.name for j in joints],
    }


def main():
    parser = argparse.ArgumentParser(description="Batch process URDF files")
    parser.add_argument("--input-dir", required=True)
    parser.add_argument("--output", default="./outputs/report.json")
    args = parser.parse_args()
    
    input_dir = Path(args.input_dir)
    # urdf_files = list(input_dir.glob("*.urdf"))   # ①用 Python的.glob 遍历文件夹
    urdf_files = robot_core_py.list_urdf_files(str(input_dir))   # ②用 C++ 侧的 list_urdf_files 遍历文件夹
    print(f"Found {len(urdf_files)} URDF files")
    
    # 串行版本
    # results = [parse_one(f) for f in urdf_files]
    
    # 并发版本 (I/O 密集时用 ThreadPoolExecutor)
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(parse_one, urdf_files))
        
    report = {
        "total files": len(results),
        "files": results,
    }
    
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
        
    print(f"Report saved to {args.output}")
    
    
if __name__ == "__main__":
    main() 