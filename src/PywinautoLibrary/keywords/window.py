# -*- coding: utf-8 -*-
"""Window-related keywords for PywinautoLibrary."""

import uiautomation as auto

from robotlibcore import keyword

from ..base import LibraryComponent
from ..errors import WindowNotFound
from ..locators.elementfinder import ElementFinder


class WindowKeywords(LibraryComponent):
    """Keywords for managing Windows UI windows."""

    def __init__(self, library):
        """Initialize WindowKeywords.

        Args:
            library: The main library instance.
        """
        LibraryComponent.__init__(self, library)
        self.element_finder = ElementFinder()

    @keyword
    def open_window(self, locator: str) -> None:
        """Open a window based on the given locator.

        Args:
            locator: The locator of the window to open.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
        # Find the element using the locator
        element = self.element_finder.find_element(locator)
        
        # Make sure we have a proper window control
        window = None
        if element.ControlType == auto.ControlType.WindowControl:
            window = element
        else:
            # Try to find the closest window ancestor
            parent = element
            while parent and parent.ControlType != auto.ControlType.WindowControl:
                parent = parent.GetParentControl()
            if parent:
                window = parent
            else:
                # Fallback to finding top-level windows by name
                top_level_windows = auto.GetRootControl().FindAll(auto.WindowControl, depth=1)
                for win in top_level_windows:
                    if locator.lower() in win.Name.lower():
                        window = win
                        break
        
        if not window:
            raise WindowNotFound(f"Window '{locator}' not found.")
        
        # Activate the window
        window.SetForeground()
        self.library.current_window = window
        self.info(f"Opened window '{locator}'")

    @keyword
    def close_window(self, locator: str = None) -> None:
        """Close a window based on the given locator.

        Args:
            locator: The locator of the window to close, or None to close the current window.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
        if locator is None:
            window = self.library.current_window
            if window is None:
                raise WindowNotFound("No current window to close.")
        else:
            window = self.element_finder.find_element(locator)
            if window.ControlType != auto.ControlType.WindowControl:
                window = window.GetTopLevelControl()
        window.Close()
        if self.library.current_window == window:
            self.library.current_window = None
        self.info(f"Closed window '{locator or 'current'}'")

    @keyword
    def activate_window(self, locator: str) -> None:
        """Activate a window based on the given locator.

        Args:
            locator: The locator of the window to activate.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
        window = self.element_finder.find_element(locator)
        if window.ControlType != auto.ControlType.WindowControl:
            window = window.GetTopLevelControl()
        window.SetForeground()
        self.library.current_window = window
        self.info(f"Activated window '{locator}'")

    @keyword
    def maximize_window(self, locator: str = None) -> None:
        """Maximize a window.

        Args:
            locator: The locator of the window to maximize, or None to maximize the current window.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
        window = self._get_window(locator)
        window.Maximize()
        self.info(f"Maximized window '{locator or 'current'}'")

    @keyword
    def minimize_window(self, locator: str = None) -> None:
        """Minimize a window.

        Args:
            locator: The locator of the window to minimize, or None to minimize the current window.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
        window = self._get_window(locator)
        window.Minimize()
        self.info(f"Minimized window '{locator or 'current'}'")

    @keyword
    def restore_window(self, locator: str = None) -> None:
        """Restore a window from maximized or minimized state.

        Args:
            locator: The locator of the window to restore, or None to restore the current window.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
        window = self._get_window(locator)
        window.Restore()
        self.info(f"Restored window '{locator or 'current'}'")

    @keyword
    def window_should_be_open(self, locator: str) -> None:
        """Verify that a window is open.

        Args:
            locator: The locator of the window to check.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
        self.element_finder.find_element(locator)
        self.info(f"Verified window '{locator}' is open")

    @keyword
    def window_should_be_closed(self, locator: str) -> None:
        """Verify that a window is closed.

        Args:
            locator: The locator of the window to check.
        """
        try:
            self.element_finder.find_element(locator)
            raise AssertionError(f"Window '{locator}' is still open")
        except WindowNotFound:
            self.info(f"Verified window '{locator}' is closed")

    @keyword
    def get_window_title(self, locator: str = None) -> str:
        """Get the title of a window.

        Args:
            locator: The locator of the window, or None to get the title of the current window.

        Returns:
            The title of the window.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
        window = self._get_window(locator)
        title = window.Name
        self.info(f"Got window title: {title}")
        return title

    def _get_window(self, locator: str = None) -> auto.WindowControl:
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
            window = self.element_finder.find_element(locator)
        if window.ControlType != auto.ControlType.WindowControl:
            window = window.GetTopLevelControl()
        return window
