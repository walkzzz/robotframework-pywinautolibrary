#!/usr/bin/env python3

import os
import sys

import subprocess
from setuptools import Command, find_packages, setup
from setuptools.command.build_py import build_py
from setuptools.command.develop import develop

VERSION = "0.1.0"

CURDIR = os.path.dirname(os.path.abspath(__file__))

# 使用README.md代替README.rst
with open(os.path.join(CURDIR, "README.md"), encoding="utf-8") as f:
    README = f.read()

with open(os.path.join(CURDIR, "requirements.txt")) as f:
    REQUIREMENTS = f.read().splitlines()

with open(os.path.join(CURDIR, "requirements-dev.txt")) as f:
    REQUIREMENTS_DEV = f.read().splitlines()


# 自定义命令类，用于生成stub文件
class GenStubCommand(Command):
    """生成stub文件的自定义命令"""

    description = "生成Python类型提示文件(.pyi)"
    user_options = []

    def initialize_options(self):
        """初始化选项"""
        pass

    def finalize_options(self):
        """最终化选项"""
        pass

    def run(self):
        """运行gen-stub.py脚本生成stub文件"""
        # 运行gen-stub.py脚本
        gen_stub_script = os.path.join(CURDIR, "gen-stub.py")
        if os.path.exists(gen_stub_script):
            print("\n=== 生成stub文件 ===")
            try:
                result = subprocess.run(
                    [sys.executable, gen_stub_script, "--recursive"], check=True, capture_output=True, text=True
                )
                print(result.stdout)
                print("✅ stub文件生成成功")
            except subprocess.CalledProcessError as e:
                print(f"⚠️ stub文件生成失败: {e.stderr}")
                print(f"退出码: {e.returncode}")
        else:
            print(f"⚠️ 未找到gen-stub.py脚本，跳过stub文件生成")


# 重写build_py命令，在构建时生成stub文件
class BuildPyWithStubs(build_py):
    """构建Python包并生成stub文件"""

    def run(self):
        """运行构建和stub生成"""
        # 直接调用build_py的run方法，不使用super()
        build_py.run(self)

        # 运行stub生成
        stub_cmd = GenStubCommand(self.distribution)
        stub_cmd.initialize_options()
        stub_cmd.finalize_options()
        stub_cmd.run()


# 重写develop命令，在开发安装时生成stub文件
class DevelopWithStubs(develop):
    """开发模式安装并生成stub文件"""

    def run(self):
        """运行开发安装和stub生成"""
        # 直接调用develop的run方法，不使用super()
        develop.run(self)

        # 运行stub生成
        stub_cmd = GenStubCommand(self.distribution)
        stub_cmd.initialize_options()
        stub_cmd.finalize_options()
        stub_cmd.run()


setup(
    name="robotframework-pywinautolibrary",
    version=VERSION,
    description="Windows UI automation library for Robot Framework",
    long_description=README,
    author="PywinautoLibrary Team",
    author_email="pywinautolibrary@example.com",
    url="https://github.com/pywinautolibrary/robotframework-pywinautolibrary",
    license="Apache License 2.0",
    keywords="robotframework testing testautomation pywinauto windows",
    platforms=["Windows"],
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Framework :: Robot Framework",
        "Framework :: Robot Framework :: Library",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: Apache Software License",
        "Operating System :: Microsoft :: Windows",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Software Development :: Testing",
        "Topic :: Software Development :: Quality Assurance",
    ],
    package_dir={"": "src"},
    packages=find_packages("src"),
    install_requires=REQUIREMENTS,
    extras_require={
        "dev": REQUIREMENTS_DEV,
    },
    include_package_data=True,
    setup_requires=[
        "setuptools>=40.8.0",
    ],
    python_requires=">=3.8",
    zip_safe=False,
    cmdclass={
        "gen_stub": GenStubCommand,
        "build_py": BuildPyWithStubs,
        "develop": DevelopWithStubs,
    },
)
