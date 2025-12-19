from ..base import LibraryComponent as LibraryComponent
from ..errors import ElementNotEnabled as ElementNotEnabled, ElementNotFound as ElementNotFound, ElementNotVisible as ElementNotVisible, PywinautoLibraryError as PywinautoLibraryError
from ..locators.elementfinder import ElementFinder as ElementFinder
from robotlibcore import keyword

class ControlKeywords(LibraryComponent):
    """Keywords for interacting with Windows UI controls."""
    def __init__(self, library) -> None:
        """Initialize ControlKeywords.

        Args:
            library: The main library instance.
        """
    @keyword
    def click_element(self, locator: str) -> None:
        """### Click Element
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Click an element based on the given locator.
        - `locator`: The locator of the element to click. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Click Element    name:OK
        # 另一个示例，使用不同的定位器格式
        Click Element    automation_id:btnSubmit
        # 使用正则表达式定位器
        Click Element    name_re:.*Submit.*
        ```
        """
    @keyword
    def double_click_element(self, locator: str) -> None:
        """### Double Click Element
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Double-click an element based on the given locator.
        - `locator`: The locator of the element to double-click. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Double Click Element    name:File
        # 另一个示例，使用不同的定位器格式
        Double Click Element    class_name:TreeItem
        # 使用正则表达式定位器
        Double Click Element    name_re:.*Document.*
        ```
        """
    @keyword
    def right_click_element(self, locator: str) -> None:
        """### Right Click Element
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Right-click an element based on the given locator.
        - `locator`: The locator of the element to right-click. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Right Click Element    name:File
        # 另一个示例，使用不同的定位器格式
        Right Click Element    automation_id:treeNode
        # 使用正则表达式定位器
        Right Click Element    name_re:.*Folder.*
        ```
        """
    @keyword
    def input_text(self, locator: str, text: str) -> None:
        """### Input Text
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`, `text`
        
        **Description:**
        Input text into an element based on the given locator.
        This keyword attempts multiple methods to input text into a control:
        1. For standard edit controls: Uses `set_edit_text` method
        2. For rich edit controls: Uses `type_keys` method with spaces enabled
        3. For other controls: Uses direct keyboard input via `send_keys`
        - `locator`: The locator of the element to input text into. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        - `text`: The text to input into the element.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Input Text    name:Edit    Hello, Robot Framework!
        # 另一个示例，使用不同的定位器格式
        Input Text    automation_id:txtUsername    testuser
        # 使用正则表达式定位器
        Input Text    name_re:.*Search.*    How to use Robot Framework
        ```
        """
    @keyword
    def clear_text(self, locator: str) -> None:
        '''### Clear Text
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Clear text from an element based on the given locator.
        This keyword attempts multiple methods to clear text from a control:
        1. For standard edit controls: Uses `set_edit_text("")` method
        2. For rich edit controls: Uses `type_keys("^a{DELETE}")` to select all and delete
        3. For other controls: Uses direct keyboard input via `send_keys("^a{DELETE}")`
        - `locator`: The locator of the element to clear text from. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Clear Text    name:Edit
        # 另一个示例，使用不同的定位器格式
        Clear Text    automation_id:txtUsername
        # 使用正则表达式定位器
        Clear Text    name_re:.*Search.*
        ```
        '''
    @keyword
    def get_text(self, locator: str) -> str:
        """### Get Text
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Get the text from an element based on the given locator.
        - `locator`: The locator of the element to get text from. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        ${text}    Get Text    name:Label
        # 另一个示例，使用不同的定位器格式
        ${button_text}    Get Text    automation_id:btnSubmit
        # 使用正则表达式定位器
        ${status}    Get Text    name_re:.*Status.*
        ```
        """
    @keyword
    def get_element_attribute(self, locator: str, attribute: str) -> str:
        """### Get Element Attribute
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`, `attribute`
        
        **Description:**
        Get an attribute from an element based on the given locator.
        - `locator`: The locator of the element to get the attribute from. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        - `attribute`: The name of the attribute to get, such as 'is_enabled', 'is_visible', 'window_text', etc.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        ${enabled}    Get Element Attribute    name:Button    is_enabled
        # 另一个示例，获取可见性属性
        ${visible}    Get Element Attribute    automation_id:Dialog    is_visible
        # 获取元素的窗口文本
        ${text}    Get Element Attribute    class_name:Label    window_text
        ```
        """
    @keyword
    def element_should_exist(self, locator: str) -> None:
        """### Element Should Exist
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Verify that an element exists.
        - `locator`: The locator of the element to check. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Element Should Exist    name:Button
        # 另一个示例，使用不同的定位器格式
        Element Should Exist    automation_id:Dialog
        # 使用正则表达式定位器
        Element Should Exist    name_re:.*Status.*
        ```
        """
    @keyword
    def element_should_not_exist(self, locator: str) -> None:
        """### Element Should Not Exist
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Verify that an element does not exist.
        - `locator`: The locator of the element to check. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Element Should Not Exist    name:ErrorDialog
        # 另一个示例，使用不同的定位器格式
        Element Should Not Exist    automation_id:LoadingIndicator
        # 使用正则表达式定位器
        Element Should Not Exist    name_re:.*Popup.*
        ```
        """
    @keyword
    def element_should_be_visible(self, locator: str) -> None:
        """### Element Should Be Visible
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Verify that an element is visible.
        - `locator`: The locator of the element to check. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Element Should Be Visible    name:Button
        # 另一个示例，使用不同的定位器格式
        Element Should Be Visible    automation_id:Dialog
        # 使用正则表达式定位器
        Element Should Be Visible    name_re:.*Status.*
        ```
        """
    @keyword
    def element_should_be_enabled(self, locator: str) -> None:
        """### Element Should Be Enabled
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Verify that an element is enabled.
        - `locator`: The locator of the element to check. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Element Should Be Enabled    name:OK
        # 另一个示例，使用不同的定位器格式
        Element Should Be Enabled    automation_id:btnSubmit
        # 使用正则表达式定位器
        Element Should Be Enabled    name_re:.*Save.*
        ```
        """
    @keyword
    def select_checkbox(self, locator: str) -> None:
        """### Select Checkbox
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Select a checkbox based on the given locator.
        - `locator`: The locator of the checkbox to select. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Select Checkbox    name:Agree
        # 另一个示例，使用不同的定位器格式
        Select Checkbox    automation_id:chkTerms
        # 使用正则表达式定位器
        Select Checkbox    name_re:.*Enable.*
        ```
        """
    @keyword
    def deselect_checkbox(self, locator: str) -> None:
        """### Deselect Checkbox
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Deselect a checkbox based on the given locator.
        - `locator`: The locator of the checkbox to deselect. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Deselect Checkbox    name:Agree
        # 另一个示例，使用不同的定位器格式
        Deselect Checkbox    automation_id:chkTerms
        # 使用正则表达式定位器
        Deselect Checkbox    name_re:.*Enable.*
        ```
        """
    @keyword
    def checkbox_should_be_selected(self, locator: str) -> None:
        """### Checkbox Should Be Selected
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Verify that a checkbox is selected.
        - `locator`: The locator of the checkbox to check. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Checkbox Should Be Selected    name:Agree
        # 另一个示例，使用不同的定位器格式
        Checkbox Should Be Selected    automation_id:chkTerms
        # 使用正则表达式定位器
        Checkbox Should Be Selected    name_re:.*Enable.*
        ```
        """
    @keyword
    def checkbox_should_not_be_selected(self, locator: str) -> None:
        """### Checkbox Should Not Be Selected
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Verify that a checkbox is not selected.
        - `locator`: The locator of the checkbox to check. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Checkbox Should Not Be Selected    name:Agree
        # 另一个示例，使用不同的定位器格式
        Checkbox Should Not Be Selected    automation_id:chkTerms
        # 使用正则表达式定位器
        Checkbox Should Not Be Selected    name_re:.*Enable.*
        ```
        """
    @keyword
    def select_radio_button(self, locator: str) -> None:
        """### Select Radio Button
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Select a radio button based on the given locator.
        - `locator`: The locator of the radio button to select. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Select Radio Button    name:Option1
        # 另一个示例，使用不同的定位器格式
        Select Radio Button    automation_id:radioMale
        # 使用正则表达式定位器
        Select Radio Button    name_re:.*Option.*
        ```
        """
    @keyword
    def radio_button_should_be_selected(self, locator: str) -> None:
        """### Radio Button Should Be Selected
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Verify that a radio button is selected.
        - `locator`: The locator of the radio button to check. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Radio Button Should Be Selected    name:Option1
        # 另一个示例，使用不同的定位器格式
        Radio Button Should Be Selected    automation_id:radioMale
        # 使用正则表达式定位器
        Radio Button Should Be Selected    name_re:.*Option.*
        ```
        """
    @keyword
    def find_element(self, locator: str) -> any:
        """Find an element based on the given locator.

        Args:
            locator: The locator of the element to find.

        Returns:
            The found element.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
