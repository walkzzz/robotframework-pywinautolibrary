#!/usr/bin/env python3
"""自动生成Python类型提示文件(.pyi)的脚本

使用Python标准库的stubgen工具生成类型提示文件。
支持生成单个模块或整个项目的stub文件。

Usage:
    python gen-stub.py [options]
    python gen-stub.py --module PywinautoLibrary
    python gen-stub.py --output stubs
    python gen-stub.py --recursive --ignore __pycache__
"""

import os
import sys
from pathlib import Path

import argparse
import subprocess


def parse_args():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(description="自动生成Python类型提示文件(.pyi)")

    parser.add_argument("--module", "-m", help="要生成stub的模块名", default="PywinautoLibrary")
    parser.add_argument("--output", "-o", help="输出目录", default="src")
    parser.add_argument("--recursive", "-r", action="store_true", help="递归生成所有子模块")
    parser.add_argument(
        "--ignore",
        "-i",
        action="append",
        help="要忽略的目录或文件",
        default=["__pycache__", ".git", ".trae", ".pytest_cache"],
    )
    parser.add_argument("--pythonpath", "-p", help="Python路径", default="src")

    return parser.parse_args()


def find_stubgen():
    """查找stubgen可执行文件"""
    # 尝试直接运行stubgen
    try:
        subprocess.run(["stubgen", "--version"], capture_output=True, check=True)
        return "stubgen"
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass

    # 尝试从Python脚本目录查找
    python_scripts = os.path.join(os.path.expanduser("~"), "AppData", "Roaming", "Python", "Python312", "Scripts")
    stubgen_path = os.path.join(python_scripts, "stubgen.exe")
    if os.path.exists(stubgen_path):
        return stubgen_path

    # 尝试从PATH中查找
    for path in os.environ.get("PATH", "").split(os.pathsep):
        stubgen_path = os.path.join(path, "stubgen.exe")
        if os.path.exists(stubgen_path):
            return stubgen_path

    return None


def generate_stubs(args):
    """生成stub文件"""
    # 设置Python路径
    env = os.environ.copy()
    if "PYTHONPATH" in env:
        env["PYTHONPATH"] = f"{args.pythonpath}{os.pathsep}{env['PYTHONPATH']}"
    else:
        env["PYTHONPATH"] = args.pythonpath

    # 查找stubgen
    stubgen_cmd = find_stubgen()
    if stubgen_cmd is None:
        print(f"\n=== 错误 ===")
        print(f"未找到stubgen工具。")
        print(f"请确保mypy已安装，并且stubgen.exe在PATH中。")
        print(f"你可以尝试使用完整路径运行stubgen:")
        print(
            f"  {os.path.join(os.path.expanduser('~'), 'AppData', 'Roaming', 'Python', 'Python312', 'Scripts', 'stubgen.exe')}"
        )
        return False

    # 构建stubgen命令
    cmd = [
        stubgen_cmd,
        "--include-docstrings",
        "-o",
        args.output,
    ]

    if args.recursive:
        cmd.extend(["-p", args.module])
    else:
        cmd.extend(["-m", args.module])

    print(f"执行命令: {' '.join(cmd)}")
    print(f"Python路径: {env['PYTHONPATH']}")

    try:
        result = subprocess.run(cmd, env=env, check=True, capture_output=True, text=True)
        print("\n=== 生成成功 ===")
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n=== 生成失败 ===")
        print(f"退出码: {e.returncode}")
        print(f"标准输出: {e.stdout}")
        print(f"标准错误: {e.stderr}")
        return False
    except FileNotFoundError:
        print(f"\n=== 错误 ===")
        print(f"未找到stubgen工具。")
        return False


def main():
    """主函数"""
    args = parse_args()

    # 确保输出目录存在
    os.makedirs(args.output, exist_ok=True)

    print("Python类型提示文件生成工具")
    print("=" * 50)
    print(f"模块名: {args.module}")
    print(f"输出目录: {args.output}")
    print(f"递归模式: {'是' if args.recursive else '否'}")
    print(f"忽略项: {', '.join(args.ignore)}")
    print(f"Python路径: {args.pythonpath}")
    print("=" * 50)

    # 生成stubs
    success = generate_stubs(args)

    if success:
        print(f"\n[SUCCESS] 成功生成stub文件到 {args.output} 目录")
        sys.exit(0)
    else:
        print("\n[ERROR] 生成stub文件失败")
        sys.exit(1)


if __name__ == "__main__":
    main()
