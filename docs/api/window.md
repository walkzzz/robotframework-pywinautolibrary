# 窗口管理 API 文档

## 概述

窗口管理关键字用于控制和操作 Windows 应用程序窗口，包括打开、关闭、激活、最大化、最小化等操作。

## 关键字列表

### Open Window

**语法**：`Open Window    locator`

**描述**：打开指定的窗口。

**参数**：
- `locator`：窗口的定位器，支持所有定位策略。

**示例**：
```robotframework
Open Window    Calculator
Open Window    name:Notepad
Open Window    automation_id:MyAppMainWindow
```

**返回值**：无

### Close Window

**语法**：`Close Window    [locator]`

**描述**：关闭指定的窗口，如果未指定定位器，则关闭当前窗口。

**参数**：
- `locator`：（可选）窗口的定位器，支持所有定位策略。默认值为 None。

**示例**：
```robotframework
Close Window
Close Window    Calculator
Close Window    name:Notepad
```

**返回值**：无

### Activate Window

**语法**：`Activate Window    locator`

**描述**：激活指定的窗口，使其成为当前活动窗口。

**参数**：
- `locator`：窗口的定位器，支持所有定位策略。

**示例**：
```robotframework
Activate Window    Calculator
Activate Window    name:Notepad
```

**返回值**：无

### Maximize Window

**语法**：`Maximize Window    [locator]`

**描述**：最大化指定的窗口，如果未指定定位器，则最大化当前窗口。

**参数**：
- `locator`：（可选）窗口的定位器，支持所有定位策略。默认值为 None。

**示例**：
```robotframework
Maximize Window
Maximize Window    Calculator
```

**返回值**：无

### Minimize Window

**语法**：`Minimize Window    [locator]`

**描述**：最小化指定的窗口，如果未指定定位器，则最小化当前窗口。

**参数**：
- `locator`：（可选）窗口的定位器，支持所有定位策略。默认值为 None。

**示例**：
```robotframework
Minimize Window
Minimize Window    Calculator
```

**返回值**：无

### Restore Window

**语法**：`Restore Window    [locator]`

**描述**：将窗口从最大化或最小化状态恢复到正常大小，如果未指定定位器，则恢复当前窗口。

**参数**：
- `locator`：（可选）窗口的定位器，支持所有定位策略。默认值为 None。

**示例**：
```robotframework
Restore Window
Restore Window    Calculator
```

**返回值**：无

### Window Should Be Open

**语法**：`Window Should Be Open    locator`

**描述**：验证指定的窗口是否处于打开状态。

**参数**：
- `locator`：窗口的定位器，支持所有定位策略。

**示例**：
```robotframework
Window Should Be Open    Calculator
Window Should Be Open    name:Notepad
```

**返回值**：无

**异常**：如果窗口未打开，将抛出 `WindowNotFound` 异常。

### Window Should Be Closed

**语法**：`Window Should Be Closed    locator`

**描述**：验证指定的窗口是否处于关闭状态。

**参数**：
- `locator`：窗口的定位器，支持所有定位策略。

**示例**：
```robotframework
Window Should Be Closed    Calculator
Window Should Be Closed    name:Notepad
```

**返回值**：无

**异常**：如果窗口仍然打开，将抛出 `AssertionError` 异常。

### Get Window Title

**语法**：`Get Window Title    [locator]`

**描述**：获取指定窗口的标题，如果未指定定位器，则获取当前窗口的标题。

**参数**：
- `locator`：（可选）窗口的定位器，支持所有定位策略。默认值为 None。

**示例**：
```robotframework
${title}    Get Window Title
${calc_title}    Get Window Title    Calculator
```

**返回值**：字符串，窗口的标题。
