*** Settings ***
Library           PywinautoLibrary
Library           OperatingSystem
Documentation     截图操作示例测试用例
...               展示PywinautoLibrary中截图相关关键字的使用

*** Variables ***
${SCREENSHOT_DIR}    ${OUTPUTDIR}/screenshots

*** Test Cases ***
测试窗口截图
    [Documentation]    测试窗口截图功能
    [Tags]              smoke
    Create Directory    ${SCREENSHOT_DIR}
    Open Window        Calculator
    Sleep              1s
    # 捕获整个页面截图
    Capture Page Screenshot    ${SCREENSHOT_DIR}/calculator_full.png
    Sleep              1s
    Close Window

测试元素截图
    [Documentation]    测试元素截图功能
    [Tags]              regression
    Create Directory    ${SCREENSHOT_DIR}
    Open Window        Calculator
    Sleep              1s
    # 捕获特定元素截图
    Capture Element Screenshot    name:1    ${SCREENSHOT_DIR}/calculator_button_1.png
    Capture Element Screenshot    name:2    ${SCREENSHOT_DIR}/calculator_button_2.png
    Sleep              1s
    Close Window

测试多窗口截图
    [Documentation]    测试多窗口截图功能
    [Tags]              regression
    Create Directory    ${SCREENSHOT_DIR}
    # 打开多个窗口并截图
    Open Window        Calculator
    Sleep              1s
    Capture Page Screenshot    ${SCREENSHOT_DIR}/calculator_1.png
    
    Open Window        Notepad
    Sleep              1s
    Capture Page Screenshot    ${SCREENSHOT_DIR}/notepad_1.png
    
    # 切换回计算器并截图
    Activate Window    Calculator
    Sleep              1s
    Capture Page Screenshot    ${SCREENSHOT_DIR}/calculator_2.png
    
    # 关闭所有窗口
    Close Window
    # 注意：记事本会提示保存，实际测试中需要处理这个弹窗
    Close Window
