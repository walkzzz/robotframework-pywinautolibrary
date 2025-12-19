# -*- coding: utf-8 -*-
"""Control-related keywords for PywinautoLibrary."""

from robotlibcore import keyword

from ..base import LibraryComponent
from ..errors import ElementNotEnabled, ElementNotFound, ElementNotVisible, PywinautoLibraryError
from ..locators.elementfinder import ElementFinder


class ControlKeywords(LibraryComponent):
    """Keywords for interacting with Windows UI controls."""

    def __init__(self, library):
        """Initialize ControlKeywords.

        Args:
            library: The main library instance.
        """
        LibraryComponent.__init__(self, library)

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
        element = self.find_element(locator)
        if not element.is_enabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")
        element.click()
        self.info(f"Clicked element '{locator}'")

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
        element = self.find_element(locator)
        if not element.is_enabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")
        element.double_click()
        self.info(f"Double-clicked element '{locator}'")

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
        element = self.find_element(locator)
        element.right_click()
        self.info(f"Right-clicked element '{locator}'")

    def _set_control_text(self, element: any, text: str) -> None:
        """Helper method to set text for different types of controls.

        Args:
            element: The UI element to set text for.
            text: The text to set.

        Raises:
            PywinautoLibraryError: If all text input methods fail.
        """
        # Try different methods to set text based on control type
        try:
            # Method 1: For standard edit controls
            element.set_edit_text(text)
        except AttributeError:
            try:
                # Method 2: For rich edit controls - just use type_keys
                element.type_keys(text, with_spaces=True)
            except AttributeError:
                try:
                    # Method 3: For other controls that accept keyboard input - use keyboard module directly
                    from pywinauto.keyboard import send_keys

                    send_keys(text)
                except Exception as e:
                    raise PywinautoLibraryError(f"Failed to input text: {str(e)}")

    def _clear_control_text(self, element: any) -> None:
        """Helper method to clear text for different types of controls.

        Args:
            element: The UI element to clear text from.
        """
        # Try different methods to clear text based on control type
        try:
            # Method 1: For standard edit controls
            element.set_edit_text("")
        except AttributeError:
            try:
                # Method 2: For rich edit controls - use type_keys to clear
                element.type_keys("^a{DELETE}")
            except AttributeError:
                try:
                    # Method 3: For other controls
                    from pywinauto.keyboard import send_keys

                    send_keys("^a{DELETE}")
                except Exception as e:
                    # If all methods fail, just return without error
                    self.info(f"Could not clear text: {str(e)}")
                    return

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
        element = self.find_element(locator)
        if not element.is_enabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")

        # First clear any existing text
        self._clear_control_text(element)

        # Set the new text
        self._set_control_text(element, text)

        self.info(f"Input text '{text}' into element '{locator}'")

    @keyword
    def clear_text(self, locator: str) -> None:
        """### Clear Text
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
        """
        element = self.find_element(locator)
        if not element.is_enabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")

        # Clear the text using the helper method
        self._clear_control_text(element)

        self.info(f"Cleared text from element '{locator}'")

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
        element = self.find_element(locator)
        text = element.window_text()
        self.info(f"Got text '{text}' from element '{locator}'")
        return text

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
        element = self.find_element(locator)
        # In pywinauto, we can access properties through element_info
        try:
            if hasattr(element.element_info, attribute):
                attribute_value = getattr(element.element_info, attribute)
            else:
                # Try as a method
                if hasattr(element, attribute):
                    method = getattr(element, attribute)
                    if callable(method):
                        attribute_value = method()
                    else:
                        attribute_value = method
                else:
                    attribute_value = ""
        except:
            attribute_value = ""
        self.info(f"Got attribute '{attribute}' with value '{attribute_value}' from element '{locator}'")
        return str(attribute_value)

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
        # If find_element doesn't raise an exception, the element exists
        self.find_element(locator)
        self.info(f"Verified element '{locator}' exists")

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
        try:
            self.find_element(locator)
            raise AssertionError(f"Element '{locator}' exists but should not.")
        except ElementNotFound:
            self.info(f"Verified element '{locator}' does not exist")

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
        element = self.find_element(locator)
        if not element.is_visible():
            raise ElementNotVisible(f"Element '{locator}' is not visible.")
        self.info(f"Verified element '{locator}' is visible")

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
        element = self.find_element(locator)
        if not element.is_enabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")
        self.info(f"Verified element '{locator}' is enabled")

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
        element = self.find_element(locator)
        if not element.is_enabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")
        # Pywinauto handles checkbox selection through click if not already selected
        if not element.get_toggle_state():
            element.click()
        self.info(f"Selected checkbox '{locator}'")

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
        element = self.find_element(locator)
        if not element.is_enabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")
        # Pywinauto handles checkbox deselection through click if already selected
        if element.get_toggle_state():
            element.click()
        self.info(f"Deselected checkbox '{locator}'")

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
        element = self.find_element(locator)
        if not element.get_toggle_state():
            raise AssertionError(f"Checkbox '{locator}' is not selected.")
        self.info(f"Verified checkbox '{locator}' is selected")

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
        element = self.find_element(locator)
        if element.get_toggle_state():
            raise AssertionError(f"Checkbox '{locator}' is selected.")
        self.info(f"Verified checkbox '{locator}' is not selected")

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
        element = self.find_element(locator)
        if not element.is_enabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")
        # Pywinauto handles radio button selection through click
        element.click()
        self.info(f"Selected radio button '{locator}'")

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
        element = self.find_element(locator)
        if not element.get_toggle_state():
            raise AssertionError(f"Radio button '{locator}' is not selected.")
        self.info(f"Verified radio button '{locator}' is selected")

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
        element = self.find_element(locator)
        self.info(f"Found element '{locator}'")
        return element
