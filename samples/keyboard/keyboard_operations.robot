*** Settings ***
Library           PywinautoLibrary
Documentation     键盘操作示例测试用例
...               展示PywinautoLibrary中键盘相关关键字的使用

*** Test Cases ***
测试基础键盘输入
    [Documentation]    测试基本的键盘输入功能
    [Tags]              smoke
    Open Window        Calculator
    Sleep              1s
    # 使用键盘输入数字和运算符
    Type Text          123
    Type Text          +
    Type Text          456
    Type Text          =
    Sleep              1s
    Close Window

测试特殊按键输入
    [Documentation]    测试特殊按键的输入
    [Tags]              smoke
    Open Window        Notepad
    Sleep              1s
    # 输入文本并使用特殊按键
    Type Text          Hello, World!
    Press Keys         {ENTER}
    Type Text          This is a test.
    Press Modifier and Key    CONTROL  a
    Press Modifier and Key    CONTROL  c
    Press Keys         {ENTER}
    Press Modifier and Key    CONTROL  v
    Sleep              1s
    Close Window
    # 注意：记事本会提示保存，实际测试中需要处理这个弹窗

测试组合按键
    [Documentation]    测试组合按键的使用
    [Tags]              regression
    Open Window        Notepad
    Sleep              1s
    # 使用组合按键进行操作
    Type Text          Line 1
    Press Keys         {ENTER}
    Type Text          Line 2
    Press Keys         {ENTER}
    Type Text          Line 3
    # 选择所有文本
    Press Keys Together    CONTROL  a
    # 复制文本
    Press Keys Together    CONTROL  c
    # 粘贴文本
    Press Keys Together    CONTROL  v
    Sleep              1s
    Close Window
    # 注意：记事本会提示保存，实际测试中需要处理这个弹窗
