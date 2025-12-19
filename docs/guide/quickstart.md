# 快速入门指南

## 概述

本指南将帮助您快速开始使用 RobotFramework PywinautoLibrary 进行 Windows UI 自动化测试。

## 安装

### 环境要求

- Python 3.8 或更高版本
- Windows 7 或更高版本
- Robot Framework 4.0 或更高版本

### 安装步骤

1. **安装 Robot Framework**

```bash
pip install robotframework
```

2. **安装 PywinautoLibrary**

```bash
pip install robotframework-pywinautolibrary
```

3. **验证安装**

```bash
pip list | grep robotframework-pywinautolibrary
```

## 第一个测试用例

让我们创建一个简单的测试用例，来测试 Windows 计算器应用。

### 创建测试文件

创建一个名为 `first_test.robot` 的文件，内容如下：

```robotframework
*** Settings ***
Library           PywinautoLibrary
Documentation     第一个 PywinautoLibrary 测试用例

*** Test Cases ***
测试计算器加法
    [Documentation]    测试计算器的加法功能
    [Tags]             calculator    smoke
    
    # 打开计算器应用
    Open Window      Calculator
    
    # 点击数字 1
    Click Element    name:1
    
    # 点击加号
    Click Element    name:+
    
    # 点击数字 2
    Click Element    name:2
    
    # 点击等号
    Click Element    name:=
    
    # 关闭计算器
    Close Window
```

### 运行测试

在命令行中运行测试：

```bash
robot first_test.robot
```

### 查看测试结果

测试运行完成后，会生成三个文件：

- `output.xml`：测试结果的 XML 格式
- `log.html`：详细的 HTML 格式日志
- `report.html`：HTML 格式的测试报告

在浏览器中打开 `report.html` 可以查看测试结果。

## 测试用例详解

### 测试用例结构

每个 Robot Framework 测试用例包含以下部分：

1. **Settings**：配置测试库和资源
2. **Test Cases**：定义测试用例
3. **Keywords**：定义自定义关键字（可选）
4. **Variables**：定义变量（可选）
5. **Comments**：添加注释

### 使用 PywinautoLibrary

在测试用例中，我们使用了以下 PywinautoLibrary 关键字：

1. `Open Window`：打开指定的窗口
2. `Click Element`：点击指定的元素
3. `Close Window`：关闭当前窗口

### 定位策略

在上面的测试用例中，我们使用了 `name:` 定位策略，通过元素的名称来定位元素。PywinautoLibrary 支持多种定位策略，详见 [定位策略指南](locators.md)。

## 进阶示例

下面是一个更复杂的示例，展示了更多 PywinautoLibrary 的功能：

```robotframework
*** Settings ***
Library           PywinautoLibrary
Documentation     进阶测试示例

*** Test Cases ***
测试记事本
    [Documentation]    测试记事本应用的基本功能
    [Tags]             notepad    functional
    
    # 打开记事本
    Open Window      Notepad
    
    # 等待记事本窗口可见
    Wait For Element Visible    Edit
    
    # 在记事本中输入文本
    Type Text        Hello, PywinautoLibrary!
    
    # 保存文件
    Press Modifier And Key    Ctrl    S
    
    # 输入文件名并保存
    Type Text        test.txt
    Press Key        Enter
    
    # 关闭记事本
    Press Modifier And Key    Ctrl    W
    
    # 确认不保存更改
    Wait For Window    name:Notepad
    Click Element    name:Don't Save
```

## 常见问题

### 1. 为什么找不到计算器应用？

**原因**：不同版本的 Windows 计算器应用的名称可能不同。

**解决方法**：
- 在 Windows 10/11 中，计算器应用的名称是 "Calculator"
- 在旧版本的 Windows 中，计算器应用的名称可能是 "calc.exe"
- 可以尝试使用完整路径：`Open Window    C:\Windows\System32\calc.exe`

### 2. 为什么点击元素失败？

**原因**：
- 元素可能尚未完全加载
- 元素可能隐藏或不可见
- 定位策略不正确

**解决方法**：
- 添加适当的等待时间：`Wait For Element Visible    name:Button    timeout=5s`
- 尝试使用不同的定位策略
- 确保元素在当前窗口中可见

### 3. 如何查看元素的属性？

**解决方法**：
- 使用 Windows SDK 中的 Inspect.exe 工具
- 使用 UI Automation Verify 工具
- 使用 PywinautoLibrary 的 `Get Element Attribute` 关键字

## 下一步

- 学习更多 [定位策略](locators.md)
- 了解 [窗口管理](window_management.md)
- 掌握 [控件交互](control_interaction.md)
- 学习 [键盘和鼠标操作](keyboard_mouse.md)
- 了解 [等待机制](waiting.md)

## 资源

- [Robot Framework 官方文档](https://robotframework.org/robotframework/latest/RobotFrameworkUserGuide.html)
- [PywinautoLibrary API 文档](../api/index.md)
- [示例代码](../../samples/)

## 相关链接

- [安装和配置](../installation.md)
- [定位策略指南](locators.md)
- [窗口管理指南](window_management.md)
- [控件交互指南](control_interaction.md)
