# 等待操作 API 文档

## 概述

等待操作关键字用于处理 Windows 应用程序中的异步行为，确保测试在执行后续操作之前等待适当的条件满足。

## 关键字列表

### Wait For Element

**语法**：`Wait For Element    locator    [timeout]`

**描述**：等待指定的元素存在。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。
- `timeout`：（可选）最大等待时间，支持多种时间单位（如 1s, 500ms, 1m）。默认值为 None，使用库的默认超时设置。

**示例**：
```robotframework
Wait For Element    name:Button
Wait For Element    name:Button    timeout=10
Wait For Element    automation_id:txtUsername    timeout=5s
```

**返回值**：无

**异常**：
- `TimeoutError`：如果元素在指定时间内未找到

### Wait For Element Visible

**语法**：`Wait For Element Visible    locator    [timeout]`

**描述**：等待指定的元素可见。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。
- `timeout`：（可选）最大等待时间，支持多种时间单位（如 1s, 500ms, 1m）。默认值为 None，使用库的默认超时设置。

**示例**：
```robotframework
Wait For Element Visible    name:Button
Wait For Element Visible    name:Button    timeout=10
Wait For Element Visible    automation_id:Dialog    timeout=5s
```

**返回值**：无

**异常**：
- `TimeoutError`：如果元素在指定时间内不可见

### Wait For Element Enabled

**语法**：`Wait For Element Enabled    locator    [timeout]`

**描述**：等待指定的元素启用。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。
- `timeout`：（可选）最大等待时间，支持多种时间单位（如 1s, 500ms, 1m）。默认值为 None，使用库的默认超时设置。

**示例**：
```robotframework
Wait For Element Enabled    name:Button
Wait For Element Enabled    name:Button    timeout=10
Wait For Element Enabled    automation_id:btnSubmit    timeout=5s
```

**返回值**：无

**异常**：
- `TimeoutError`：如果元素在指定时间内未启用

### Wait For Element Not Exists

**语法**：`Wait For Element Not Exists    locator    [timeout]`

**描述**：等待指定的元素不存在。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。
- `timeout`：（可选）最大等待时间，支持多种时间单位（如 1s, 500ms, 1m）。默认值为 None，使用库的默认超时设置。

**示例**：
```robotframework
Wait For Element Not Exists    name:LoadingIndicator
Wait For Element Not Exists    name:LoadingIndicator    timeout=10
Wait For Element Not Exists    automation_id:Popup    timeout=5s
```

**返回值**：无

**异常**：
- `TimeoutError`：如果元素在指定时间内仍然存在

### Wait For Element Not Visible

**语法**：`Wait For Element Not Visible    locator    [timeout]`

**描述**：等待指定的元素不可见。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。
- `timeout`：（可选）最大等待时间，支持多种时间单位（如 1s, 500ms, 1m）。默认值为 None，使用库的默认超时设置。

**示例**：
```robotframework
Wait For Element Not Visible    name:Notification
Wait For Element Not Visible    name:Notification    timeout=10
Wait For Element Not Visible    automation_id:ErrorMessage    timeout=5s
```

**返回值**：无

**异常**：
- `TimeoutError`：如果元素在指定时间内仍然可见

### Wait For Window

**语法**：`Wait For Window    locator    [timeout]`

**描述**：等待指定的窗口存在。

**参数**：
- `locator`：窗口的定位器，支持所有定位策略。
- `timeout`：（可选）最大等待时间，支持多种时间单位（如 1s, 500ms, 1m）。默认值为 None，使用库的默认超时设置。

**示例**：
```robotframework
Wait For Window    Calculator
Wait For Window    Calculator    timeout=10
Wait For Window    name:Dialog    timeout=5s
```

**返回值**：无

**异常**：
- `TimeoutError`：如果窗口在指定时间内未找到

### Wait For Window Closed

**语法**：`Wait For Window Closed    locator    [timeout]`

**描述**：等待指定的窗口关闭。

**参数**：
- `locator`：窗口的定位器，支持所有定位策略。
- `timeout`：（可选）最大等待时间，支持多种时间单位（如 1s, 500ms, 1m）。默认值为 None，使用库的默认超时设置。

**示例**：
```robotframework
Wait For Window Closed    Calculator
Wait For Window Closed    Calculator    timeout=10
Wait For Window Closed    name:Dialog    timeout=5s
```

**返回值**：无

**异常**：
- `TimeoutError`：如果窗口在指定时间内未关闭

### Wait Until Page Contains

**语法**：`Wait Until Page Contains    text    [timeout]`

**描述**：等待页面包含指定的文本。

**参数**：
- `text`：要等待的文本内容。
- `timeout`：（可选）最大等待时间，支持多种时间单位（如 1s, 500ms, 1m）。默认值为 None，使用库的默认超时设置。

**示例**：
```robotframework
Wait Until Page Contains    Welcome
Wait Until Page Contains    Welcome    timeout=10
Wait Until Page Contains    Product added to cart    timeout=5s
```

**返回值**：无

**异常**：
- `TimeoutError`：如果文本在指定时间内未找到

### Wait Until Page Does Not Contain

**语法**：`Wait Until Page Does Not Contain    text    [timeout]`

**描述**：等待页面不包含指定的文本。

**参数**：
- `text`：要等待消失的文本内容。
- `timeout`：（可选）最大等待时间，支持多种时间单位（如 1s, 500ms, 1m）。默认值为 None，使用库的默认超时设置。

**示例**：
```robotframework
Wait Until Page Does Not Contain    Loading
Wait Until Page Does Not Contain    Loading    timeout=10
Wait Until Page Does Not Contain    Error    timeout=5s
```

**返回值**：无

**异常**：
- `TimeoutError`：如果文本在指定时间内仍然存在

### Sleep

**语法**：`Sleep    seconds`

**描述**：暂停测试执行指定的时间。

**参数**：
- `seconds`：要暂停的时间，可以是数字或字符串格式。支持的格式包括：
  - 数字：直接指定秒数，如 `1` 表示 1 秒
  - 字符串格式：
    - `1s`：1 秒
    - `500ms`：500 毫秒
    - `1m`：1 分钟
    - `1h`：1 小时

**示例**：
```robotframework
Sleep    1
Sleep    1.5
Sleep    500ms
Sleep    1m
```

**返回值**：无

**异常**：无

## 等待策略详解

PywinautoLibrary 提供了多种等待策略，用于处理不同的异步场景：

1. **存在等待**：使用 `Wait For Element` 等待元素被创建
2. **可见等待**：使用 `Wait For Element Visible` 等待元素可见
3. **启用等待**：使用 `Wait For Element Enabled` 等待元素可用
4. **消失等待**：使用 `Wait For Element Not Exists` 等待元素消失
5. **不可见等待**：使用 `Wait For Element Not Visible` 等待元素不可见
6. **窗口等待**：使用 `Wait For Window` 和 `Wait For Window Closed` 等待窗口状态变化
7. **文本等待**：使用 `Wait Until Page Contains` 和 `Wait Until Page Does Not Contain` 等待文本变化

### 选择合适的等待策略

选择合适的等待策略对于编写可靠的自动化测试非常重要：

- 当你需要与元素交互时，应该等待元素可见且启用
- 当你需要验证元素是否存在时，使用存在等待
- 当你需要处理异步加载时，使用可见等待
- 当你需要处理弹窗消失时，使用消失等待或不可见等待
- 当你需要验证操作结果时，使用文本等待

### 最佳实践

1. **避免硬编码等待**：优先使用条件等待，而不是固定时间的 `Sleep`
2. **合理设置超时**：根据应用响应速度设置适当的超时时间
3. **在关键操作前等待**：在需要与元素交互前，确保元素已准备好
4. **在操作后验证**：在执行关键操作后，验证操作结果
5. **结合多种等待策略**：对于复杂场景，可能需要结合多种等待策略

## 超时设置

PywinautoLibrary 使用默认超时设置，可以通过以下方式修改：

```robotframework
# 在导入库时设置默认超时
*** Settings ***
Library           PywinautoLibrary    timeout=10

# 或者在测试用例中动态设置
Set Library Setting    timeout    15
```

## 常见问题

### 1. 为什么等待总是超时？

**原因**：
- 元素可能永远不会满足等待条件
- 定位策略不正确
- 应用可能已经崩溃

**解决方法**：
- 检查应用是否正常运行
- 验证定位策略是否正确
- 检查元素是否确实会满足等待条件
- 增加超时时间或调整等待策略

### 2. 如何调试等待问题？

**解决方法**：
- 在等待前添加日志，记录等待开始
- 在等待后添加日志，记录等待结束
- 尝试使用不同的等待策略
- 临时增加超时时间，观察实际需要的时间
- 使用截图功能，查看等待时的应用状态
