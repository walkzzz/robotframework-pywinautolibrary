*** Settings ***
Library           PywinautoLibrary
Documentation     等待操作示例测试用例
...               展示PywinautoLibrary中等待相关关键字的使用

*** Test Cases ***
测试元素等待
    [Documentation]    测试元素等待功能
    [Tags]              smoke
    Open Window        Calculator
    Sleep              1s
    # 等待元素出现（这里计算器元素应该立即出现）
    Wait For Element    name:1    5s
    Wait For Element Visible    name:1    5s
    Wait For Element Enabled    name:1    5s
    
    Click Element      name:1
    Click Element      name:+ 
    Click Element      name:2
    Click Element      name:= 
    Sleep              1s
    Close Window

测试窗口等待
    [Documentation]    测试窗口等待功能
    [Tags]              regression
    # 打开窗口并等待
    Open Window        Notepad
    Wait For Window    Notepad    10s
    Window Should Be Open    Notepad
    
    # 关闭窗口并等待
    Close Window
    Wait For Window Closed    Notepad    10s
    Window Should Be Closed    Notepad

测试元素不存在等待
    [Documentation]    测试元素不存在等待功能
    [Tags]              regression
    Open Window        Calculator
    Sleep              1s
    # 等待一个不存在的元素消失（应该立即通过）
    Wait For Element Not Exists    name:non_existent_element    5s
    
    # 等待一个不存在的元素不可见（应该立即通过）
    Wait For Element Not Visible    name:non_existent_element    5s
    
    Close Window

测试页面包含元素等待
    [Documentation]    测试页面包含元素等待功能
    [Tags]              regression
    Open Window        Calculator
    Sleep              1s
    # 等待页面包含特定元素
    Wait Until Page Contains    name:1    5s
    Wait Until Page Contains    name:+    5s
    Wait Until Page Contains    name:=    5s
    
    # 等待页面不包含特定元素
    Wait Until Page Does Not Contain    name:non_existent_element    5s
    
    Close Window
