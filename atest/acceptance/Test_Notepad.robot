*** Settings ***
Library           PywinautoLibrary
Documentation     Test cases for PywinautoLibrary

*** Test Cases ***
Open Notepad and Input Text
    [Documentation]    Test opening Notepad, inputting text, and closing it
    [Tags]             smoke
    
    # Open Notepad
    Open Window      Notepad
    
    # Maximize the window
    Maximize Window
    
    # Input text into the edit control
    Input Text       Edit         Hello, Robot Framework!
    
    # Wait for 1 second to see the result
    Sleep            1s
    
    # Capture a screenshot
    Capture Page Screenshot    notepad_screenshot.png
    
    # Get the text from the edit control
    ${text}=         Get Text      Edit
    Should Be Equal  ${text}       Hello, Robot Framework!
    
    # Close the window
    Close Window
    
    # Verify the window is closed
    Window Should Be Closed    Notepad

*** Keywords ***
# Add any custom keywords here if needed
