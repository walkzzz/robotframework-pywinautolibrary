*** Settings ***
Library           PywinautoLibrary
Documentation     窗口管理示例

*** Test Cases ***
测试窗口基本操作
    [Documentation]    测试窗口的打开、关闭、最大化、最小化等基本操作
    [Tags]             window    basic
    
    # 打开计算器应用
    Open Window      Calculator
    Window Should Be Open    Calculator
    
    # 最大化窗口
    Maximize Window    Calculator
    
    # 最小化窗口
    Minimize Window    Calculator
    
    # 恢复窗口
    Restore Window    Calculator
    
    # 获取窗口标题
    ${title}    Get Window Title    Calculator
    Log    计算器窗口标题: ${title}
    
    # 激活窗口
    Activate Window    Calculator
    
    # 关闭窗口
    Close Window    Calculator
    Window Should Be Closed    Calculator

测试多窗口操作
    [Documentation]    测试多个窗口的切换和管理
    [Tags]             window    multiple
    
    # 打开计算器
    Open Window      Calculator
    Window Should Be Open    Calculator
    
    # 打开记事本
    Open Window      Notepad
    Window Should Be Open    Notepad
    
    # 获取当前窗口标题
    ${current_title}    Get Window Title
    Log    当前窗口标题: ${current_title}
    
    # 切换到计算器窗口
    Activate Window    Calculator
    Sleep    1
    
    # 切换到记事本窗口
    Activate Window    Notepad
    Sleep    1
    
    # 关闭所有窗口
    Close Window    Notepad
    Close Window    Calculator
    
    # 验证窗口已关闭
    Window Should Be Closed    Notepad
    Window Should Be Closed    Calculator
