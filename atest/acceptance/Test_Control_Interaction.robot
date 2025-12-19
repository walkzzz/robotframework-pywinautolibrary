*** Settings ***
Library           PywinautoLibrary
Documentation     Test cases for control interaction keywords

*** Test Cases ***
Test Element Existence
    [Documentation]    Test element existence keywords
    [Tags]             control
    
    # Open Notepad
    Open Window      Notepad
    
    # Verify the edit control exists
    Element Should Exist    Edit
    
    # Verify a non-existent element does not exist
    Element Should Not Exist    non_existent_element
    
    # Close the window
    Close Window

Test Element Visibility and Enablement
    [Documentation]    Test element visibility and enablement keywords
    [Tags]             control
    
    # Open Notepad
    Open Window      Notepad
    
    # Verify the edit control is visible and enabled
    Element Should Be Visible    Edit
    Element Should Be Enabled    Edit
    
    # Close the window
    Close Window

Test Mouse Operations
    [Documentation]    Test mouse operation keywords
    [Tags]             mouse
    
    # Open Notepad
    Open Window      Notepad
    
    # Move mouse over the edit control
    Move Mouse Over Element    Edit
    
    # Click the edit control
    Click Element    Edit
    
    # Double-click the edit control
    Double Click Element    Edit
    
    # Right-click the edit control
    Right Click Element    Edit
    
    # Close the window
    Close Window

Test Keyboard Operations
    [Documentation]    Test keyboard operation keywords
    [Tags]             keyboard
    
    # Open Notepad
    Open Window      Notepad
    
    # Type text using keyboard
    Type Text        Hello, Keyboard!
    
    # Press some keys
    Press Key        Tab
    Press Keys       Enter    Backspace
    
    # Press modifier keys
    Press Modifier And Key    Ctrl    A
    Press Modifier And Key    Ctrl    C
    
    # Close the window
    Close Window

Test Waiting Keywords
    [Documentation]    Test waiting keywords
    [Tags]             waiting
    
    # Open Notepad
    Wait For Window      Notepad    timeout=5s
    
    # Wait for the edit control to be visible
    Wait For Element Visible      Edit    timeout=3s
    
    # Close the window
    Close Window
    
    # Wait for the window to be closed
    Wait For Window Closed      Notepad    timeout=5s
