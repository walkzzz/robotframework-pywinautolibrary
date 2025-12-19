*** Settings ***
Library           PywinautoLibrary
Documentation     控件交互示例

*** Test Cases ***
测试控件点击操作
    [Documentation]    测试按钮的点击、双击、右键点击操作
    [Tags]             control    click
    
    # 打开记事本应用
    Open Window      Notepad
    
    # 点击编辑区域
    Click Element    Edit
    
    # 双击编辑区域
    Double Click Element    Edit
    
    # 右键点击编辑区域
    Right Click Element    Edit
    
    # 关闭记事本
    Close Window
    Window Should Be Closed    Notepad

测试文本输入操作
    [Documentation]    测试文本的输入、清除和获取操作
    [Tags]             control    text
    
    # 打开记事本应用
    Open Window      Notepad
    
    # 输入文本
    Input Text    Edit    Hello, PywinautoLibrary!
    Sleep    0.5
    
    # 获取文本
    ${text}    Get Text    Edit
    Log    输入的文本: ${text}
    
    # 清除文本
    Clear Text    Edit
    Sleep    0.5
    
    # 验证文本已清除
    ${cleared_text}    Get Text    Edit
    Should Be Equal    ${cleared_text}    ""
    
    # 关闭记事本
    Close Window
    Window Should Be Closed    Notepad

测试复选框和单选按钮操作
    [Documentation]    测试复选框和单选按钮的选择和验证
    [Tags]             control    checkbox    radio
    
    # 打开计算器（计算器没有复选框，这里仅作示例）
    Open Window      Calculator
    
    # 注意：由于计算器应用没有复选框和单选按钮，
    # 这个测试用例仅作为语法示例，实际运行会失败
    # 在实际应用中，您需要替换为有这些控件的应用
    # Select Checkbox    automation_id:chkOption
    # Checkbox Should Be Selected    automation_id:chkOption
    # Select Radio Button    automation_id:radioOption1
    # Radio Button Should Be Selected    automation_id:radioOption1
    
    # 关闭计算器
    Close Window
    Window Should Be Closed    Calculator
