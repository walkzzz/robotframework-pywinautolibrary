# 窗口管理指南

## 概述

窗口管理是 Windows UI 自动化测试中的重要组成部分，PywinautoLibrary 提供了一系列关键字用于控制和操作 Windows 应用程序窗口。本指南将详细介绍这些关键字的使用方法和最佳实践。

## 窗口管理关键字

PywinautoLibrary 提供了以下窗口管理关键字：

1. `Open Window`：打开指定的窗口
2. `Close Window`：关闭窗口
3. `Activate Window`：激活窗口
4. `Maximize Window`：最大化窗口
5. `Minimize Window`：最小化窗口
6. `Restore Window`：恢复窗口
7. `Window Should Be Open`：验证窗口是否打开
8. `Window Should Be Closed`：验证窗口是否关闭
9. `Get Window Title`：获取窗口标题

## 窗口管理关键字使用示例

### 1. 打开窗口

```robotframework
# 打开计算器应用
Open Window    Calculator

# 打开记事本应用
Open Window    Notepad

# 使用完整路径打开应用
Open Window    C:\Windows\System32\mspaint.exe
```

### 2. 关闭窗口

```robotframework
# 关闭当前窗口
Close Window

# 关闭指定窗口
Close Window    Calculator

# 使用定位器关闭窗口
Close Window    automation_id:MainWindow
```

### 3. 激活窗口

```robotframework
# 激活计算器窗口
Activate Window    Calculator

# 激活记事本窗口
Activate Window    Notepad
```

### 4. 窗口状态控制

```robotframework
# 最大化当前窗口
Maximize Window

# 最大化指定窗口
Maximize Window    Calculator

# 最小化当前窗口
Minimize Window

# 最小化指定窗口
Minimize Window    Notepad

# 恢复当前窗口
Restore Window

# 恢复指定窗口
Restore Window    Calculator
```

### 5. 验证窗口状态

```robotframework
# 验证窗口是否打开
Window Should Be Open    Calculator

# 验证窗口是否关闭
Window Should Be Closed    Notepad

# 使用定位器验证窗口
Window Should Be Open    automation_id:MainWindow
```

### 6. 获取窗口标题

```robotframework
# 获取当前窗口标题
${title}    Get Window Title

# 获取指定窗口标题
${calc_title}    Get Window Title    Calculator

# 打印窗口标题
Log    当前窗口标题: ${title}
```

## 窗口管理最佳实践

### 1. 始终验证窗口状态

在执行窗口操作后，建议验证窗口状态，确保操作成功：

```robotframework
# 打开窗口并验证
Open Window    Calculator
Window Should Be Open    Calculator

# 关闭窗口并验证
Close Window    Calculator
Window Should Be Closed    Calculator
```

### 2. 使用适当的定位策略

对于窗口定位，建议使用以下策略：

1. **应用名称**：如 `Calculator`、`Notepad` 等
2. **automation_id**：如果窗口有唯一的自动化 ID
3. **name**：如果窗口有唯一且稳定的名称
4. **name_re**：如果窗口名称有变化但有固定模式

### 3. 处理多窗口场景

在处理多窗口场景时，需要注意窗口的激活状态和操作顺序：

```robotframework
# 打开多个窗口
Open Window    Calculator
Open Window    Notepad

# 激活计算器并执行操作
Activate Window    Calculator
Click Element    name:1
Click Element    name:+

# 激活记事本并执行操作
Activate Window    Notepad
Input Text    Edit    Hello, World!

# 关闭所有窗口
Close Window    Notepad
Close Window    Calculator
```

### 4. 处理窗口切换

在自动化测试中，经常需要处理窗口切换场景，如弹出对话框等：

```robotframework
# 打开主应用
Open Window    MainApp

# 执行操作，触发对话框
Click Element    automation_id:btnShowDialog

# 等待对话框出现
Wait For Window    automation_id:DialogWindow

# 处理对话框
Click Element    automation_id:btnOK

# 验证对话框关闭
Wait For Window Closed    automation_id:DialogWindow
```

### 5. 合理设置超时

在处理窗口操作时，建议设置合理的超时时间，确保窗口有足够时间响应：

```robotframework
# 等待窗口出现，超时时间 10 秒
Wait For Window    automation_id:MainWindow    timeout=10

# 等待窗口关闭，超时时间 5 秒
Wait For Window Closed    automation_id:DialogWindow    timeout=5
```

## 窗口管理常见问题

### 1. 为什么无法打开窗口？

**原因**：
- 应用程序路径不正确
- 应用程序名称拼写错误
- 应用程序可能已被其他进程占用
- 应用程序需要管理员权限运行

**解决方法**：
- 检查应用程序路径是否正确
- 验证应用程序名称拼写
- 确保没有其他实例正在运行
- 以管理员身份运行测试脚本

### 2. 为什么无法关闭窗口？

**原因**：
- 窗口可能已经关闭
- 窗口可能被其他窗口遮挡
- 窗口可能需要确认操作才能关闭

**解决方法**：
- 先验证窗口是否存在
- 激活窗口后再尝试关闭
- 处理窗口的关闭确认对话框

### 3. 如何处理无响应的窗口？

**解决方法**：
- 设置合理的超时时间
- 使用 `Wait For Window` 关键字等待窗口响应
- 考虑添加错误处理机制

### 4. 如何处理多个同名窗口？

**解决方法**：
- 使用更具体的定位策略
- 结合窗口标题和其他属性定位
- 使用 `Get Window Title` 获取所有窗口标题，然后选择特定窗口

## 窗口管理进阶技巧

### 1. 使用窗口标题进行动态定位

```robotframework
# 获取所有窗口标题
${titles}    Get Window Titles

# 遍历窗口标题，找到包含特定文本的窗口
:FOR    ${title}    IN    @{titles}
    Exit For Loop If    'Main' in ${title}
    Log    检查窗口: ${title}

# 激活找到的窗口
Activate Window    ${title}
```

### 2. 结合等待机制使用

```robotframework
# 打开应用，等待窗口出现
Open Window    MainApp
Wait For Window    automation_id:MainWindow    timeout=10

# 执行操作，等待结果窗口
Click Element    automation_id:btnProcess
Wait For Window    automation_id:ResultWindow    timeout=15

# 处理结果窗口
Click Element    automation_id:btnOK
Wait For Window Closed    automation_id:ResultWindow    timeout=5
```

### 3. 使用变量管理窗口

```robotframework
# 定义窗口定位器变量
${CALCULATOR}    Set Variable    Calculator
${NOTEPAD}    Set Variable    Notepad

# 使用变量打开窗口
Open Window    ${CALCULATOR}
Open Window    ${NOTEPAD}

# 使用变量关闭窗口
Close Window    ${CALCULATOR}
Close Window    ${NOTEPAD}
```

## 最佳实践总结

1. **始终验证窗口状态**：在执行窗口操作后，验证窗口状态
2. **使用适当的定位策略**：选择可靠的窗口定位方法
3. **处理多窗口场景**：注意窗口激活状态和操作顺序
4. **合理设置超时**：给窗口足够的响应时间
5. **处理窗口切换**：正确处理弹出窗口和对话框
6. **使用变量管理窗口**：提高测试用例的可维护性
7. **结合等待机制**：确保窗口操作的可靠性

## 相关链接

- [快速入门指南](quickstart.md)
- [定位策略指南](locators.md)
- [控件交互指南](control_interaction.md)
- [API 文档](../api/window.md)
