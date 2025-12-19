# RobotFramework PywinautoLibrary

RobotFramework PywinautoLibrary是一个用于Windows UI自动化测试的Robot Framework库，基于pywinauto库实现。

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
| class_name | class_name:类名 | class_name:Button |
| id | id:自动化ID | id:12345 |
| automation_id | automation_id:自动化ID | automation_id:12345 |
| name_re | name_re:正则表达式 | name_re:.*OK.* |
| class_name_re | class_name_re:正则表达式 | class_name_re:Button.* |
| control_type | control_type:控件类型 | control_type:Button |

### 超时设置

支持多种时间单位：
- 毫秒：`500ms`
- 秒：`5s` 或 `5`
- 分钟：`1m`
- 小时：`1h`

## API文档

### 窗口管理
- `open_window` - 打开指定窗口
- `close_window` - 关闭窗口
- `activate_window` - 激活窗口
- `maximize_window` - 最大化窗口
- `minimize_window` - 最小化窗口
- `restore_window` - 恢复窗口
- `window_should_be_open` - 验证窗口是否打开
- `window_should_be_closed` - 验证窗口是否关闭
- `get_window_title` - 获取窗口标题

### 元素操作
- `click_element` - 点击元素
- `double_click_element` - 双击元素
- `right_click_element` - 右键点击元素
- `input_text` - 输入文本
- `clear_text` - 清除文本
- `get_text` - 获取文本
- `get_element_attribute` - 获取元素属性
- `element_should_exist` - 验证元素存在
- `element_should_not_exist` - 验证元素不存在
- `element_should_be_visible` - 验证元素可见
- `element_should_be_enabled` - 验证元素可用
- `select_checkbox` - 选择复选框
- `deselect_checkbox` - 取消选择复选框
- `checkbox_should_be_selected` - 验证复选框已选择
- `checkbox_should_not_be_selected` - 验证复选框未选择
- `select_radio_button` - 选择单选按钮
- `radio_button_should_be_selected` - 验证单选按钮已选择
- `find_element` - 查找元素

### 等待操作
- `wait_for_element` - 等待元素出现
- `wait_for_element_visible` - 等待元素可见
- `wait_for_element_enabled` - 等待元素可用
- `wait_for_element_not_exists` - 等待元素不存在
- `wait_for_element_not_visible` - 等待元素不可见
- `wait_for_window` - 等待窗口出现
- `wait_for_window_closed` - 等待窗口关闭
- `wait_until_page_contains` - 等待页面包含元素
- `wait_until_page_does_not_contain` - 等待页面不包含元素
- `sleep` - 等待指定时间

### 键盘操作
- `type_text` - 输入文本
- `press_key` - 按下单个按键
- `press_keys` - 按下多个按键
- `press_modifier_and_key` - 按下修饰键和单个按键
- `press_modifier_and_keys` - 按下修饰键和多个按键
- `press_keys_together` - 同时按下多个按键
- `input_special_keys` - 输入特殊按键

### 鼠标操作
- `click_mouse_at_coordinates` - 在指定坐标点击鼠标
- `double_click_mouse_at_coordinates` - 在指定坐标双击鼠标
- `right_click_mouse_at_coordinates` - 在指定坐标右键点击鼠标
- `move_mouse_to_coordinates` - 移动鼠标到指定坐标
- `move_mouse_over_element` - 移动鼠标到元素上
- `drag_and_drop` - 拖动并放下元素
- `drag_and_drop_by_offset` - 拖动元素到指定偏移量
- `scroll_mouse_wheel` - 滚动鼠标滚轮

### 截图操作
- `capture_page_screenshot` - 捕获页面截图
- `capture_element_screenshot` - 捕获元素截图
- `capture_screenshot` - 捕获屏幕截图

### 失败处理
- `register_keyword_to_run_on_failure` - 注册失败时执行的关键字
- `get_keyword_to_run_on_failure` - 获取失败时执行的关键字
- `disable_keyword_to_run_on_failure` - 禁用失败时执行的关键字
- `enable_keyword_to_run_on_failure` - 启用失败时执行的关键字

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
│       └── errors.py                # 错误定义
├── atest/                           # 验收测试
├── tests/                           # 单元测试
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
