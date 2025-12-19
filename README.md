# RobotFramework PywinautoLibrary

RobotFramework PywinautoLibrary是一个功能强大的Windows UI自动化测试库，专为Robot Framework设计，基于pywinauto库实现，使用uiautomation技术进行Windows UI元素的精确定位和交互。

## 项目简介

PywinautoLibrary提供了丰富的关键字集，用于自动化Windows桌面应用程序的测试，支持多种控件类型和操作方式，包括：

- 窗口管理（打开、关闭、激活、最大化、最小化等）
- 控件交互（点击、双击、右键点击、输入文本等）
- 键盘和鼠标操作
- 元素属性获取和验证
- 等待机制和超时控制
- 截图功能

该库设计简洁易用，同时提供了强大的定位和操作能力，适合各种复杂的Windows桌面应用自动化测试场景。

## 许可证

Apache License 2.0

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
    # 注意：计算器应用的结果控件名称可能因系统版本而异
    Close Window
```

### 使用场景

PywinautoLibrary适用于多种Windows桌面应用自动化测试场景：

1. **常规桌面应用测试**：如记事本、计算器、画图等Windows内置应用
2. **企业级应用测试**：如Office套件、ERP系统、CRM系统等
3. **自定义Windows应用测试**：使用各种技术栈开发的Windows桌面应用
4. **UI组件测试**：测试特定UI控件的行为和交互
5. **回归测试**：自动化执行重复的测试场景，确保功能稳定
6. **跨应用测试**：测试多个应用之间的交互和数据传递

### 最佳实践

为了获得最佳的自动化测试效果，建议遵循以下最佳实践：

1. **使用唯一的定位策略**：优先使用自动化ID（automation_id），其次是名称（name），最后考虑其他定位方式
2. **合理设置超时**：根据应用响应速度设置适当的超时时间，避免测试执行时间过长
3. **使用等待机制**：在关键操作之间添加适当的等待，确保元素完全加载
4. **结构化测试用例**：将测试用例按照功能模块和测试场景进行组织
5. **添加适当的日志**：使用Robot Framework的日志关键字记录测试执行过程
6. **处理异常情况**：添加适当的异常处理机制，提高测试的健壮性
7. **定期维护测试用例**：随着应用的更新，定期检查和更新测试用例中的定位策略
8. **使用Page Object模式**：对于复杂应用，考虑使用Page Object模式组织测试代码
9. **结合数据驱动测试**：对于相似的测试场景，使用数据驱动方式提高测试复用性
10. **定期清理测试环境**：确保测试执行前后环境状态一致，避免测试间的相互影响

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
├── src/                    # 源代码目录
│   └── PywinautoLibrary/   # 主库目录
│       ├── __init__.py     # 主库类，定义PywinautoLibrary类
│       ├── base/           # 基础组件，包含LibraryComponent基类
│       ├── keywords/       # 关键字实现，按功能分类（window.py, control.py等）
│       ├── locators/       # 定位器，包含ElementFinder类用于元素查找
│       └── errors.py       # 错误定义，包含所有自定义异常类
├── atest/                  # 验收测试，使用Robot Framework语法编写的端到端测试
├── tests/                  # 测试目录
│   ├── unit/              # 单元测试，使用pytest编写的组件级测试
│   └── integration/       # 集成测试，测试不同模块间的交互
├── setup.py                # 项目配置，包含安装和构建配置
├── requirements.txt        # 生产依赖声明
├── requirements-dev.txt    # 开发依赖声明
└── README.md               # 项目文档
```

### 测试环境搭建

#### 1. 安装Python
- 确保安装了Python 3.8或更高版本
- 推荐使用Python 3.10，兼容性最好

#### 2. 创建虚拟环境
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# 或在Linux/macOS上使用 source venv/bin/activate
```

#### 3. 安装开发依赖
```bash
pip install -r requirements-dev.txt
```

#### 4. 安装pre-commit钩子（可选但推荐）
```bash
pre-commit install
```

### 开发流程
1. 创建虚拟环境并激活
2. 安装开发依赖
3. 实现功能或修复bug
4. 编写测试用例
5. 运行测试
6. 提交代码

### 代码规范
- 遵循PEP 8编码规范
- 使用Type Hints标注所有函数和方法
- 编写完整的文档字符串
- 为新功能编写单元测试
- 运行代码格式化工具（black, isort）
- 运行静态检查工具（flake8, mypy）

## 测试

### 测试类型说明

#### 单元测试（tests/unit/）
- 测试单个组件或函数的功能
- 使用pytest框架编写
- 测试速度快，便于定位问题
- 重点测试核心逻辑和边界情况

#### 集成测试（tests/integration/）
- 测试不同模块间的交互
- 使用pytest框架编写
- 测试组件组合使用时的正确性

#### 验收测试（atest/）
- 使用Robot Framework语法编写
- 测试完整的业务流程
- 模拟真实用户使用场景
- 验证库在实际使用中的正确性

### 运行测试

#### 运行单元测试
```bash
python -m pytest tests/unit -v
```

#### 运行集成测试
```bash
python -m pytest tests/integration -v
```

#### 运行验收测试
```bash
robot atest
```

#### 运行所有测试
```bash
python -m pytest -v
robot atest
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

## 版本历史

详细的版本历史请参考 [VERSIONS.rst](VERSIONS.rst) 文件。

## 变更日志

最新的变更日志请参考 [CHANGES.rst](CHANGES.rst) 文件。

## 常见问题解答（FAQ）

### 1. 为什么我无法定位到某些元素？

**原因**：
- 元素可能尚未完全加载
- 元素可能隐藏或不可见
- 定位策略不正确
- 应用使用了特殊的UI框架

**解决方法**：
- 添加适当的等待时间，使用`Wait For Element`或`Wait For Element Visible`关键字
- 确保元素在当前上下文中可见
- 尝试使用不同的定位策略，优先使用自动化ID
- 检查应用是否使用了非标准UI框架，可能需要特殊处理

### 2. 为什么测试在某些环境下通过，在其他环境下失败？

**原因**：
- 不同Windows版本的UI控件名称或属性可能不同
- 显示分辨率或缩放设置不同
- 应用版本差异

**解决方法**：
- 使用更通用的定位策略
- 避免使用依赖于位置的定位
- 为不同环境编写适配的测试用例
- 在测试前标准化环境设置

### 3. 如何处理应用程序的弹窗？

**解决方法**：
- 使用`Wait For Window`关键字等待弹窗出现
- 处理弹窗后继续主测试流程
- 在测试结束后确保所有弹窗都已关闭

### 4. 如何提高测试执行速度？

**解决方法**：
- 减少不必要的等待时间
- 使用更高效的定位策略
- 避免在测试中使用过多的截图操作
- 并行运行测试用例

### 5. 如何处理应用程序的异常情况？

**解决方法**：
- 使用Robot Framework的`Run Keyword And Continue On Failure`关键字
- 添加适当的异常处理逻辑
- 在测试结束时清理测试环境

## 项目信息

- **仓库**: https://github.com/your-repo/robotframework-pywinautolibrary
- **Issue Tracker**: https://github.com/your-repo/robotframework-pywinautolibrary/issues
- **关键词文档**: 可通过Robot Framework生成
- **文档网站**: https://your-repo.github.io/robotframework-pywinautolibrary/
- **示例代码**: 项目根目录下的`samples/`目录

## 未来规划

- 支持更多的Windows应用类型
- 增强元素定位能力
- 提供更多的示例代码
- 改进文档和教程
- 增加与其他Robot Framework库的集成
- 支持更多的控件类型和操作
