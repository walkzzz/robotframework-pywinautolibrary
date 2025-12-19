# 控件操作 API 文档

## 概述

控件操作关键字用于与 Windows 应用程序中的各种 UI 控件进行交互，包括点击、输入文本、获取属性等操作。

## 关键字列表

### Click Element

**语法**：`Click Element    locator`

**描述**：点击指定的元素。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。

**示例**：
```robotframework
Click Element    name:OK
Click Element    automation_id:btnSubmit
Click Element    control_type:Button
```

**返回值**：无

**异常**：
- `ElementNotFound`：如果元素未找到
- `ElementNotEnabled`：如果元素已找到但未启用

### Double Click Element

**语法**：`Double Click Element    locator`

**描述**：双击指定的元素。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。

**示例**：
```robotframework
Double Click Element    name:File
Double Click Element    automation_id:treeNode
Double Click Element    name_re:.*Document.*
```

**返回值**：无

**异常**：
- `ElementNotFound`：如果元素未找到
- `ElementNotEnabled`：如果元素已找到但未启用

### Right Click Element

**语法**：`Right Click Element    locator`

**描述**：右键点击指定的元素。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。

**示例**：
```robotframework
Right Click Element    name:File
Right Click Element    automation_id:listItem
Right Click Element    class_name:TreeViewItem
```

**返回值**：无

**异常**：
- `ElementNotFound`：如果元素未找到

### Input Text

**语法**：`Input Text    locator    text`

**描述**：向指定的元素输入文本。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。
- `text`：要输入的文本内容。

**示例**：
```robotframework
Input Text    name:Edit    Hello, Robot Framework!
Input Text    automation_id:txtUsername    testuser
Input Text    control_type:Edit    This is a test
```

**返回值**：无

**异常**：
- `ElementNotFound`：如果元素未找到
- `ElementNotEnabled`：如果元素已找到但未启用

### Clear Text

**语法**：`Clear Text    locator`

**描述**：清除指定元素中的文本。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。

**示例**：
```robotframework
Clear Text    name:Edit
Clear Text    automation_id:txtUsername
Clear Text    control_type:Edit
```

**返回值**：无

**异常**：
- `ElementNotFound`：如果元素未找到
- `ElementNotEnabled`：如果元素已找到但未启用

### Get Text

**语法**：`Get Text    locator`

**描述**：获取指定元素的文本内容。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。

**示例**：
```robotframework
${text}    Get Text    name:Label
${status}    Get Text    automation_id:statusBar
${result}    Get Text    control_type:Text
```

**返回值**：字符串，元素的文本内容。

**异常**：
- `ElementNotFound`：如果元素未找到

### Get Element Attribute

**语法**：`Get Element Attribute    locator    attribute`

**描述**：获取指定元素的属性值。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。
- `attribute`：要获取的属性名称，如 is_enabled、is_visible、window_text 等。

**示例**：
```robotframework
${enabled}    Get Element Attribute    name:Button    is_enabled
${visible}    Get Element Attribute    automation_id:Dialog    is_visible
${text}    Get Element Attribute    control_type:Label    window_text
```

**返回值**：字符串，元素的属性值。

**异常**：
- `ElementNotFound`：如果元素未找到

### Element Should Exist

**语法**：`Element Should Exist    locator`

**描述**：验证指定的元素是否存在。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。

**示例**：
```robotframework
Element Should Exist    name:Button
Element Should Exist    automation_id:txtUsername
Element Should Exist    control_type:Edit
```

**返回值**：无

**异常**：
- `ElementNotFound`：如果元素未找到

### Element Should Not Exist

**语法**：`Element Should Not Exist    locator`

**描述**：验证指定的元素是否不存在。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。

**示例**：
```robotframework
Element Should Not Exist    name:ErrorDialog
Element Should Not Exist    automation_id:LoadingIndicator
Element Should Not Exist    class_name:PopupWindow
```

**返回值**：无

**异常**：
- `AssertionError`：如果元素存在

### Element Should Be Visible

**语法**：`Element Should Be Visible    locator`

**描述**：验证指定的元素是否可见。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。

**示例**：
```robotframework
Element Should Be Visible    name:Button
Element Should Be Visible    automation_id:Dialog
Element Should Be Visible    control_type:Label
```

**返回值**：无

**异常**：
- `ElementNotFound`：如果元素未找到
- `ElementNotVisible`：如果元素已找到但不可见

### Element Should Be Enabled

**语法**：`Element Should Be Enabled    locator`

**描述**：验证指定的元素是否启用。

**参数**：
- `locator`：元素的定位器，支持所有定位策略。

**示例**：
```robotframework
Element Should Be Enabled    name:OK
Element Should Be Enabled    automation_id:btnSubmit
Element Should Be Enabled    control_type:Button
```

**返回值**：无

**异常**：
- `ElementNotFound`：如果元素未找到
- `ElementNotEnabled`：如果元素已找到但未启用

### Select Checkbox

**语法**：`Select Checkbox    locator`

**描述**：选择指定的复选框。

**参数**：
- `locator`：复选框元素的定位器，支持所有定位策略。

**示例**：
```robotframework
Select Checkbox    name:Agree
Select Checkbox    automation_id:chkTerms
Select Checkbox    control_type:CheckBox
```

**返回值**：无

**异常**：
- `ElementNotFound`：如果元素未找到
- `ElementNotEnabled`：如果元素已找到但未启用

### Deselect Checkbox

**语法**：`Deselect Checkbox    locator`

**描述**：取消选择指定的复选框。

**参数**：
- `locator`：复选框元素的定位器，支持所有定位策略。

**示例**：
```robotframework
Deselect Checkbox    name:Agree
Deselect Checkbox    automation_id:chkTerms
Deselect Checkbox    control_type:CheckBox
```

**返回值**：无

**异常**：
- `ElementNotFound`：如果元素未找到
- `ElementNotEnabled`：如果元素已找到但未启用

### Checkbox Should Be Selected

**语法**：`Checkbox Should Be Selected    locator`

**描述**：验证指定的复选框是否已选择。

**参数**：
- `locator`：复选框元素的定位器，支持所有定位策略。

**示例**：
```robotframework
Checkbox Should Be Selected    name:Agree
Checkbox Should Be Selected    automation_id:chkTerms
Checkbox Should Be Selected    control_type:CheckBox
```

**返回值**：无

**异常**：
- `ElementNotFound`：如果元素未找到
- `AssertionError`：如果复选框未选择

### Checkbox Should Not Be Selected

**语法**：`Checkbox Should Not Be Selected    locator`

**描述**：验证指定的复选框是否未选择。

**参数**：
- `locator`：复选框元素的定位器，支持所有定位策略。

**示例**：
```robotframework
Checkbox Should Not Be Selected    name:Agree
Checkbox Should Not Be Selected    automation_id:chkTerms
Checkbox Should Not Be Selected    control_type:CheckBox
```

**返回值**：无

**异常**：
- `ElementNotFound`：如果元素未找到
- `AssertionError`：如果复选框已选择

### Select Radio Button

**语法**：`Select Radio Button    locator`

**描述**：选择指定的单选按钮。

**参数**：
- `locator`：单选按钮元素的定位器，支持所有定位策略。

**示例**：
```robotframework
Select Radio Button    name:Option1
Select Radio Button    automation_id:radioMale
Select Radio Button    control_type:RadioButton
```

**返回值**：无

**异常**：
- `ElementNotFound`：如果元素未找到
- `ElementNotEnabled`：如果元素已找到但未启用

### Radio Button Should Be Selected

**语法**：`Radio Button Should Be Selected    locator`

**描述**：验证指定的单选按钮是否已选择。

**参数**：
- `locator`：单选按钮元素的定位器，支持所有定位策略。

**示例**：
```robotframework
Radio Button Should Be Selected    name:Option1
Radio Button Should Be Selected    automation_id:radioMale
Radio Button Should Be Selected    control_type:RadioButton
```

**返回值**：无

**异常**：
- `ElementNotFound`：如果元素未找到
- `AssertionError`：如果单选按钮未选择
