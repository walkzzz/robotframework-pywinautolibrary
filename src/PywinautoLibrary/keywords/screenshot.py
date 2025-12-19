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
        """Capture a screenshot of the current window.

        Args:
            filename: The filename to save the screenshot as. If None, a timestamped filename will be used.

        Returns:
            The path to the saved screenshot.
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
        """Capture a screenshot of a specific element.

        Args:
            locator: The locator of the element to capture.
            filename: The filename to save the screenshot as. If None, a timestamped filename will be used.

        Returns:
            The path to the saved screenshot.

        Raises:
            ElementNotFound: If the element cannot be found.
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
        """Capture a screenshot of the entire screen.

        Args:
            filename: The filename to save the screenshot as. If None, a timestamped filename will be used.

        Returns:
            The path to the saved screenshot.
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
