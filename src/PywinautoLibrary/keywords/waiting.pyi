from ..base import LibraryComponent as LibraryComponent
from ..errors import ElementNotFound as ElementNotFound, TimeoutError as TimeoutError
from ..locators.elementfinder import ElementFinder as ElementFinder
from _typeshed import Incomplete
from robotlibcore import keyword

class WaitingKeywords(LibraryComponent):
    """Keywords for waiting for elements and conditions."""
    element_finder: Incomplete
    def __init__(self, library) -> None:
        """Initialize WaitingKeywords.

        Args:
            library: The main library instance.
        """
    @keyword
    def wait_for_element(self, locator: str, timeout: float | str | None = None) -> None:
        """### Wait For Element
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`, `timeout=None`
        
        **Description:**
        Wait for an element to exist within the specified timeout.
        - `locator`: The locator of the element to wait for. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        - `timeout`: The maximum time to wait in seconds, or None to use the default timeout.
        
        **Example:**
        ```robot
        # 使用默认参数
        Wait For Element    name:Button
        # 部分指定参数（指定超时时间）
        Wait For Element    name:Button    timeout=10
        # 另一个示例，使用不同的定位器格式
        Wait For Element    automation_id:Dialog    timeout=5
        ```
        """
    @keyword
    def wait_for_element_visible(self, locator: str, timeout: float | str | None = None) -> None:
        """### Wait For Element Visible
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`, `timeout=None`
        
        **Description:**
        Wait for an element to become visible within the specified timeout.
        - `locator`: The locator of the element to wait for. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        - `timeout`: The maximum time to wait in seconds, or None to use the default timeout.
        
        **Example:**
        ```robot
        # 使用默认参数
        Wait For Element Visible    name:Button
        # 部分指定参数（指定超时时间）
        Wait For Element Visible    name:Button    timeout=10
        # 另一个示例，使用不同的定位器格式
        Wait For Element Visible    automation_id:Dialog    timeout=5
        ```
        """
    @keyword
    def wait_for_element_enabled(self, locator: str, timeout: float | str | None = None) -> None:
        """### Wait For Element Enabled
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`, `timeout=None`
        
        **Description:**
        Wait for an element to become enabled within the specified timeout.
        - `locator`: The locator of the element to wait for. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        - `timeout`: The maximum time to wait in seconds, or None to use the default timeout.
        
        **Example:**
        ```robot
        # 使用默认参数
        Wait For Element Enabled    name:Button
        # 部分指定参数（指定超时时间）
        Wait For Element Enabled    name:Button    timeout=10
        # 另一个示例，使用不同的定位器格式
        Wait For Element Enabled    automation_id:SubmitButton    timeout=5
        ```
        """
    @keyword
    def wait_for_element_not_exists(self, locator: str, timeout: float | str | None = None) -> None:
        """### Wait For Element Not Exists
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`, `timeout=None`
        
        **Description:**
        Wait for an element to no longer exist within the specified timeout.
        - `locator`: The locator of the element to wait for. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        - `timeout`: The maximum time to wait in seconds, or None to use the default timeout.
        
        **Example:**
        ```robot
        # 使用默认参数
        Wait For Element Not Exists    name:LoadingIndicator
        # 部分指定参数（指定超时时间）
        Wait For Element Not Exists    name:LoadingIndicator    timeout=10
        # 另一个示例，使用不同的定位器格式
        Wait For Element Not Exists    automation_id:PopupDialog    timeout=5
        ```
        """
    @keyword
    def wait_for_element_not_visible(self, locator: str, timeout: float | str | None = None) -> None:
        """### Wait For Element Not Visible
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`, `timeout=None`
        
        **Description:**
        Wait for an element to become invisible within the specified timeout.
        - `locator`: The locator of the element to wait for. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        - `timeout`: The maximum time to wait in seconds, or None to use the default timeout.
        
        **Example:**
        ```robot
        # 使用默认参数
        Wait For Element Not Visible    name:Notification
        # 部分指定参数（指定超时时间）
        Wait For Element Not Visible    name:Notification    timeout=10
        # 另一个示例，使用不同的定位器格式
        Wait For Element Not Visible    automation_id:ErrorMessage    timeout=5
        ```
        """
    @keyword
    def wait_for_window(self, locator: str, timeout: float | str | None = None) -> None:
        """### Wait For Window
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`, `timeout=None`
        
        **Description:**
        Wait for a window to exist within the specified timeout.
        - `locator`: The locator of the window to wait for. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        - `timeout`: The maximum time to wait in seconds, or None to use the default timeout.
        
        **Example:**
        ```robot
        # 使用默认参数
        Wait For Window    name:Notepad
        # 部分指定参数（指定超时时间）
        Wait For Window    name:Notepad    timeout=10
        # 另一个示例，使用不同的定位器格式
        Wait For Window    automation_id:Calculator    timeout=5
        ```
        """
    @keyword
    def wait_for_window_closed(self, locator: str, timeout: float | str | None = None) -> None:
        """### Wait For Window Closed
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`, `timeout=None`
        
        **Description:**
        Wait for a window to be closed within the specified timeout.
        - `locator`: The locator of the window to wait for. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        - `timeout`: The maximum time to wait in seconds, or None to use the default timeout.
        
        **Example:**
        ```robot
        # 使用默认参数
        Wait For Window Closed    name:Dialog
        # 部分指定参数（指定超时时间）
        Wait For Window Closed    name:Dialog    timeout=10
        # 另一个示例，使用不同的定位器格式
        Wait For Window Closed    automation_id:Popup    timeout=5
        ```
        """
    @keyword
    def wait_until_page_contains(self, text: str, timeout: float | str | None = None) -> None:
        """### Wait Until Page Contains
        **Source:** PywinautoLibrary test library
        **Arguments:** `text`, `timeout=None`
        
        **Description:**
        Wait until the page contains the given text within the specified timeout.
        - `text`: The text to wait for on the page.
        - `timeout`: The maximum time to wait in seconds, or None to use the default timeout.
        
        **Example:**
        ```robot
        # 使用默认参数
        Wait Until Page Contains    Welcome
        # 部分指定参数（指定超时时间）
        Wait Until Page Contains    Welcome    timeout=10
        # 另一个示例，使用更长的文本
        Wait Until Page Contains    Product added to cart    timeout=5
        ```
        """
    @keyword
    def wait_until_page_does_not_contain(self, text: str, timeout: float | str | None = None) -> None:
        """### Wait Until Page Does Not Contain
        **Source:** PywinautoLibrary test library
        **Arguments:** `text`, `timeout=None`
        
        **Description:**
        Wait until the page no longer contains the given text within the specified timeout.
        - `text`: The text to wait for to disappear from the page.
        - `timeout`: The maximum time to wait in seconds, or None to use the default timeout.
        
        **Example:**
        ```robot
        # 使用默认参数
        Wait Until Page Does Not Contain    Loading
        # 部分指定参数（指定超时时间）
        Wait Until Page Does Not Contain    Loading    timeout=10
        # 另一个示例，等待错误消息消失
        Wait Until Page Does Not Contain    Error: Invalid credentials    timeout=5
        ```
        """
    @keyword
    def sleep(self, seconds: str) -> None:
        """### Sleep
        **Source:** PywinautoLibrary test library
        **Arguments:** `seconds`
        
        **Description:**
        Pause the test execution for the given amount of time.
        - `seconds`: The time to sleep, can be a number or a string with units. Examples: 1, 1.5, '1s', '500ms', '1m'.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Sleep    1
        # 另一个示例，使用浮点数
        Sleep    1.5
        # 使用字符串格式的时间
        Sleep    500ms
        ```
        """
