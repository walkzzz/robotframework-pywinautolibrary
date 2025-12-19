# RobotFramework PywinautoLibrary

RobotFramework PywinautoLibrary是一个用于Windows UI自动化测试的Robot Framework库，基于uiautomation库实现。

## 安装指南

### 环境要求
- Python 3.8+
- Windows 7或更高版本

### 安装方式

#### 使用pip安装
```bash
pip install robotframework-pywinautolibrary
```

#### 从源码安装
```bash
git clone https://github.com/your-repo/robotframework-pywinautolibrary.git
cd robotframework-pywinautolibrary
pip install -e .
```

## 使用说明

### 基本用法

```robotframework
*** Settings ***
Library           PywinautoLibrary

*** Test Cases ***
Example Test
    Open Window      Calculator
    Click Element    name:1
    Click Element    name:+
    Click Element    name:2
    Click Element    name:=
    Element Text Should Be    name:Calculator Results    3
    Close Window
```

### 定位策略

PywinautoLibrary支持多种定位策略：

| 策略 | 格式 | 示例 |
|------|------|------|
| name | name:元素名称 | name:OK |
| class | class:类名 | class:Button |
| type | type:控件类型 | type:ButtonControl |
| automation_id | id:自动化ID | id:12345 |
| index | index:索引 | index:0 |
| xpath | xpath:路径 | xpath://Window/Button[@name='OK'] |

### 超时设置

支持多种时间单位：
- 毫秒：`500ms`
- 秒：`5s` 或 `5`
- 分钟：`1m`
- 小时：`1h`

## API文档

### 窗口管理
- `Open Window` - 打开指定窗口
- `Activate Window` - 激活窗口
- `Close Window` - 关闭窗口
- `Window Should Be Open` - 验证窗口是否打开

### 元素操作
- `Click Element` - 点击元素
- `Double Click Element` - 双击元素
- `Right Click Element` - 右键点击元素
- `Set Element Text` - 设置元素文本
- `Get Element Text` - 获取元素文本
- `Element Text Should Be` - 验证元素文本

### 等待操作
- `Wait For Element` - 等待元素出现
- `Wait For Element To Be Visible` - 等待元素可见
- `Wait Until Page Contains Element` - 等待页面包含元素

### 截图操作
- `Capture Screenshot` - 捕获屏幕截图
- `Capture Page Screenshot` - 捕获页面截图
- `Capture Element Screenshot` - 捕获元素截图

## 开发规范

### 项目结构
```
robotframework-pywinautolibrary/
├── src/
│   └── PywinautoLibrary/
│       ├── __init__.py              # 主库类
│       ├── base/                    # 基础组件
│       ├── keywords/                # 关键字实现
│       ├── locators/                # 定位器
│       └── utils/                   # 工具函数
├── tests/                           # 测试用例
├── setup.py                         # 项目配置
├── requirements.txt                 # 依赖声明
└── README.md                        # 项目文档
```

### 开发流程
1. 创建虚拟环境
2. 安装开发依赖
3. 实现功能
4. 编写测试用例
5. 运行测试
6. 提交代码

### 代码规范
- 遵循PEP 8编码规范
- 使用Type Hints
- 编写文档字符串
- 编写单元测试

## 测试

### 运行单元测试
```bash
python -m pytest tests/unit -v
```

### 运行集成测试
```bash
python -m pytest tests/integration -v
```

### 运行端到端测试
```bash
robot tests/end2end
```

## Stub文件生成

项目包含自动生成类型提示文件(.pyi)的脚本，可以通过以下方式生成stub文件：

### 使用gen-stub.py脚本
```bash
python gen-stub.py
```

### 支持的命令行参数
- `--module`, `-m`: 要生成stub的模块名，默认为`PywinautoLibrary`
- `--output`, `-o`: 输出目录，默认为`src`
- `--recursive`, `-r`: 递归生成所有子模块
- `--ignore`, `-i`: 要忽略的目录或文件
- `--pythonpath`, `-p`: Python路径，默认为`src`

### 通过setup.py生成
```bash
python setup.py gen_stub
```

### 在构建时自动生成
当你运行`python setup.py build`或`python setup.py develop`时，stub文件会自动生成。

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License
