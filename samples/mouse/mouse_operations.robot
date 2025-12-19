*** Settings ***
Library           PywinautoLibrary
Documentation     鼠标操作示例测试用例
...               展示PywinautoLibrary中鼠标相关关键字的使用

*** Test Cases ***
测试基本鼠标点击
    [Documentation]    测试基本的鼠标点击功能
    [Tags]              smoke
    Open Window        Calculator
    Sleep              1s
    # 使用鼠标点击元素
    Click Element      name:1
    Click Element      name:+ 
    Click Element      name:2
    Click Element      name:= 
    Sleep              1s
    Close Window

测试右键点击和双击
    [Documentation]    测试右键点击和双击功能
    [Tags]              regression
    Open Window        Notepad
    Sleep              1s
    # 测试右键点击
    Click Element      name:Edit
    Right Click Element    name:Edit
    Sleep              1s
    # 测试双击操作
    Click Element      name:TitleBar
    Double Click Element    name:TitleBar
    Sleep              1s
    Close Window
    # 注意：记事本会提示保存，实际测试中需要处理这个弹窗

测试鼠标移动和滚轮
    [Documentation]    测试鼠标移动和滚轮操作
    [Tags]              regression
    Open Window        Calculator
    Sleep              1s
    # 移动鼠标到元素上
    Move Mouse Over Element    name:7
    Sleep              1s
    # 滚动鼠标滚轮（如果计算器支持）
    Scroll Mouse Wheel    10    0
    Sleep              1s
    Close Window

测试拖拽操作
    [Documentation]    测试鼠标拖拽操作
    [Tags]              regression
    Open Window        Notepad
    Sleep              1s
    # 输入一些文本以便测试拖拽
    Type Text          This is a test for drag and drop.
    # 选择文本（使用拖拽偏移量）
    Click Element      name:Edit
    Drag And Drop By Offset    name:Edit    50    0
    Sleep              1s
    Close Window
    # 注意：记事本会提示保存，实际测试中需要处理这个弹窗
