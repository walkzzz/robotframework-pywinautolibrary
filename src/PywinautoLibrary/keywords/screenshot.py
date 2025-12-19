# -*- coding: utf-8 -*-
"""Screenshot-related keywords for PywinautoLibrary."""

import os
from typing import Optional

import time
from pywinauto import Application, findwindows
from pywinauto.controls import uiawrapper
from robotlibcore import keyword

from ..base import LibraryComponent
from ..errors import ElementNotFound
from ..locators.elementfinder import ElementFinder


class ScreenshotKeywords(LibraryComponent):
    """Keywords for taking screenshots."""

    def __init__(self, library):
        """Initialize ScreenshotKeywords.

        Args:
            library: The main library instance.
        """
        LibraryComponent.__init__(self, library)
        self.element_finder = ElementFinder()

    @keyword
    def capture_page_screenshot(self, filename: Optional[str] = None) -> str:
        """### Capture Page Screenshot
        **Source:** PywinautoLibrary test library
        **Arguments:** `filename=None`
        
        **Description:**
        Capture a screenshot of the current window and save it to a file.
        - `filename`: The filename to save the screenshot as. If None, a timestamped filename will be used. The file will be saved as PNG format.
        
        **Example:**
        ```robot
        # 使用默认参数
        Capture Page Screenshot
        # 部分指定参数（指定文件名）
        Capture Page Screenshot    filename=window_screenshot.png
        # 另一个示例，使用带有路径的文件名
        Capture Page Screenshot    filename=output/screenshot_20230101.png
        ```
        """
        if filename is None:
            timestamp = time.strftime("%Y%m%d-%H%M%S")
            filename = f"screenshot-{timestamp}.png"

        # Ensure the filename has a .png extension
        if not filename.lower().endswith(".png"):
            filename += ".png"

        # Get the current window or desktop
        window = self.library.current_window
        if window is None:
            # If no current window, connect to the desktop
            desktop_specs = findwindows.find_elements(class_name="WorkerW")  # type: ignore
            if desktop_specs:
                app = Application(backend="uia").connect(handle=desktop_specs[0].handle)
                window = app.window(handle=desktop_specs[0].handle)
            else:
                # Fallback to primary screen
                import win32con
                import win32gui
                from pywinauto import win32functions

                # Get desktop window handle
                desktop_handle = win32gui.GetDesktopWindow()
                app = Application(backend="uia").connect(handle=desktop_handle)
                window = app.window(handle=desktop_handle)

        # Capture the screenshot
        image = window.capture_as_image()
        image.save(filename)

        # Get the absolute path
        absolute_path = os.path.abspath(filename)
        self.info(f"Captured screenshot to {absolute_path}")
        return absolute_path

    @keyword
    def capture_element_screenshot(self, locator: str, filename: Optional[str] = None) -> str:
        """### Capture Element Screenshot
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`, `filename=None`
        
        **Description:**
        Capture a screenshot of a specific element and save it to a file.
        - `locator`: The locator of the element to capture. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        - `filename`: The filename to save the screenshot as. If None, a timestamped filename will be used. The file will be saved as PNG format.
        
        **Example:**
        ```robot
        # 使用默认参数（只指定元素）
        Capture Element Screenshot    name:Button
        # 部分指定参数（指定元素和文件名）
        Capture Element Screenshot    automation_id:Logo    filename=logo_screenshot.png
        # 全部指定参数，使用正则表达式定位器
        Capture Element Screenshot    name_re:.*Header.*    filename=header_element.png
        ```
        """
        element = self.element_finder.find_element(locator, self.library.current_window)

        if filename is None:
            timestamp = time.strftime("%Y%m%d-%H%M%S")
            filename = f"element-screenshot-{timestamp}.png"

        # Ensure the filename has a .png extension
        if not filename.lower().endswith(".png"):
            filename += ".png"

        # Capture the element screenshot
        image = element.capture_as_image()
        image.save(filename)

        # Get the absolute path
        absolute_path = os.path.abspath(filename)
        self.info(f"Captured element '{locator}' screenshot to {absolute_path}")
        return absolute_path

    @keyword
    def capture_screenshot(self, filename: Optional[str] = None) -> str:
        """### Capture Screenshot
        **Source:** PywinautoLibrary test library
        **Arguments:** `filename=None`
        
        **Description:**
        Capture a screenshot of the entire screen and save it to a file.
        - `filename`: The filename to save the screenshot as. If None, a timestamped filename will be used. The file will be saved as PNG format.
        
        **Example:**
        ```robot
        # 使用默认参数
        Capture Screenshot
        # 部分指定参数（指定文件名）
        Capture Screenshot    filename=fullscreen_screenshot.png
        # 另一个示例，使用带有路径的文件名
        Capture Screenshot    filename=output/fullscreen_20230101.png
        ```
        """
        if filename is None:
            timestamp = time.strftime("%Y%m%d-%H%M%S")
            filename = f"fullscreen-screenshot-{timestamp}.png"

        # Ensure the filename has a .png extension
        if not filename.lower().endswith(".png"):
            filename += ".png"

        # Capture the entire screen
        import win32con
        import win32gui
        from pywinauto import win32functions

        # Get desktop window handle
        desktop_handle = win32gui.GetDesktopWindow()
        app = Application(backend="uia").connect(handle=desktop_handle)
        desktop = app.window(handle=desktop_handle)

        image = desktop.capture_as_image()
        image.save(filename)

        # Get the absolute path
        absolute_path = os.path.abspath(filename)
        self.info(f"Captured fullscreen screenshot to {absolute_path}")
        return absolute_path
