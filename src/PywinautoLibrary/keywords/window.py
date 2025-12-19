# -*- coding: utf-8 -*-
"""Window-related keywords for PywinautoLibrary."""

from pywinauto import Application, findwindows
from pywinauto.controls import uiawrapper
from robotlibcore import keyword

from ..base import LibraryComponent
from ..errors import ElementNotFound, WindowNotFound
from ..locators.elementfinder import ElementFinder


class WindowKeywords(LibraryComponent):
    """Keywords for managing Windows UI windows."""

    def __init__(self, library):
        """Initialize WindowKeywords.

        Args:
            library: The main library instance.
        """
        LibraryComponent.__init__(self, library)

    @keyword
    def open_window(self, locator: str) -> None:
        """### Open Window
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Open a window based on the given locator.
        This keyword supports all the locator strategies defined in ElementFinder, including:
        - name:element_name
        - class_name:class_name
        - id:automation_id
        - automation_id:automation_id
        - name_re:regex
        - class_name_re:regex
        - control_type:control_type
        - `locator`: The locator of the window to open.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Open Window    name:Notepad
        # 另一个示例，使用不同的定位器格式
        Open Window    automation_id:Calculator
        # 使用正则表达式定位器
        Open Window    name_re:.*File Explorer.*
        ```
        """
        try:
            # Use the element finder to locate the window
            window = self.find_element(locator, root=None)  # root=None means search from desktop

            # Activate the window
            window.set_focus()
            self.library.current_window = window

            # Get the window title for logging
            window_title = window.window_text()
            self.info(f"Opened window '{window_title}'")
        except ElementNotFound as e:
            raise WindowNotFound(f"Window '{locator}' not found: {str(e)}")
        except Exception as e:
            raise WindowNotFound(f"Failed to open window '{locator}': {str(e)}")

    @keyword
    def close_window(self, locator: str = None) -> None:
        """### Close Window
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator=None`
        
        **Description:**
        Close a window based on the given locator.
        - `locator`: The locator of the window to close, or None to close the current window.
        
        **Example:**
        ```robot
        # 使用默认参数（关闭当前窗口）
        Close Window
        # 部分指定参数（关闭特定窗口）
        Close Window    name:Notepad
        # 另一个示例，使用不同的定位器格式
        Close Window    automation_id:Calculator
        ```
        """
        if locator is None:
            window = self.library.current_window
            if window is None:
                raise WindowNotFound("No current window to close.")
        else:
            window = self.find_element(locator)

        window.close()
        if self.library.current_window == window:
            self.library.current_window = None
        self.info(f"Closed window '{locator or 'current'}'")

    @keyword
    def activate_window(self, locator: str) -> None:
        """### Activate Window
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Activate a window based on the given locator.
        - `locator`: The locator of the window to activate. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Activate Window    name:Notepad
        # 另一个示例，使用不同的定位器格式
        Activate Window    automation_id:Calculator
        # 使用正则表达式定位器
        Activate Window    name_re:.*File Explorer.*
        ```
        """
        window = self.find_element(locator)
        window.set_focus()
        self.library.current_window = window
        self.info(f"Activated window '{locator}'")

    @keyword
    def maximize_window(self, locator: str = None) -> None:
        """### Maximize Window
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator=None`
        
        **Description:**
        Maximize a window.
        - `locator`: The locator of the window to maximize, or None to maximize the current window.
        
        **Example:**
        ```robot
        # 使用默认参数（最大化当前窗口）
        Maximize Window
        # 部分指定参数（最大化特定窗口）
        Maximize Window    name:Notepad
        # 另一个示例，使用不同的定位器格式
        Maximize Window    automation_id:Calculator
        ```
        """
        window = self._get_window(locator)
        window.maximize()
        self.info(f"Maximized window '{locator or 'current'}'")

    @keyword
    def minimize_window(self, locator: str = None) -> None:
        """### Minimize Window
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator=None`
        
        **Description:**
        Minimize a window.
        - `locator`: The locator of the window to minimize, or None to minimize the current window.
        
        **Example:**
        ```robot
        # 使用默认参数（最小化当前窗口）
        Minimize Window
        # 部分指定参数（最小化特定窗口）
        Minimize Window    name:Notepad
        # 另一个示例，使用不同的定位器格式
        Minimize Window    automation_id:Calculator
        ```
        """
        window = self._get_window(locator)
        window.minimize()
        self.info(f"Minimized window '{locator or 'current'}'")

    @keyword
    def restore_window(self, locator: str = None) -> None:
        """### Restore Window
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator=None`
        
        **Description:**
        Restore a window from maximized or minimized state to its normal size.
        - `locator`: The locator of the window to restore, or None to restore the current window.
        
        **Example:**
        ```robot
        # 使用默认参数（恢复当前窗口）
        Restore Window
        # 部分指定参数（恢复特定窗口）
        Restore Window    name:Notepad
        # 另一个示例，使用不同的定位器格式
        Restore Window    automation_id:Calculator
        ```
        """
        window = self._get_window(locator)
        window.restore()
        self.info(f"Restored window '{locator or 'current'}'")

    @keyword
    def window_should_be_open(self, locator: str) -> None:
        """### Window Should Be Open
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Verify that a window is open and accessible.
        - `locator`: The locator of the window to check. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Window Should Be Open    name:Notepad
        # 另一个示例，使用不同的定位器格式
        Window Should Be Open    automation_id:Calculator
        # 使用正则表达式定位器
        Window Should Be Open    name_re:.*File Explorer.*
        ```
        """
        self.find_element(locator)
        self.info(f"Verified window '{locator}' is open")

    @keyword
    def window_should_be_closed(self, locator: str) -> None:
        """### Window Should Be Closed
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Verify that a window is closed and not accessible.
        - `locator`: The locator of the window to check. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Window Should Be Closed    name:Notepad
        # 另一个示例，使用不同的定位器格式
        Window Should Be Closed    automation_id:Calculator
        # 使用正则表达式定位器
        Window Should Be Closed    name_re:.*Popup.*
        ```
        """
        try:
            self.find_element(locator)
            raise AssertionError(f"Window '{locator}' is still open")
        except (WindowNotFound, ElementNotFound):
            self.info(f"Verified window '{locator}' is closed")

    @keyword
    def get_window_title(self, locator: str = None) -> str:
        """### Get Window Title
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator=None`
        
        **Description:**
        Get the title of a window.
        - `locator`: The locator of the window, or None to get the title of the current window.
        
        **Example:**
        ```robot
        # 使用默认参数（获取当前窗口标题）
        ${title}    Get Window Title
        # 部分指定参数（获取特定窗口标题）
        ${notepad_title}    Get Window Title    name:Notepad
        # 另一个示例，使用不同的定位器格式
        ${calc_title}    Get Window Title    automation_id:Calculator
        ```
        """
        window = self._get_window(locator)
        title = window.window_text()
        self.info(f"Got window title: {title}")
        return title

    def _get_window(self, locator: str = None) -> uiawrapper.UIAWrapper:
        """Get a window based on the locator or current window.

        Args:
            locator: The locator of the window, or None to use the current window.

        Returns:
            The window control.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
        if locator is None:
            window = self.library.current_window
            if window is None:
                raise WindowNotFound("No current window.")
        else:
            window = self.find_element(locator)
        return window
