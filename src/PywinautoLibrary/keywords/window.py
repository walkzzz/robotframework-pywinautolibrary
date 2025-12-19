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
        self.element_finder = ElementFinder()

    @keyword
    def open_window(self, locator: str) -> None:
        """Open a window based on the given locator.

        Args:
            locator: The locator of the window to open.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
        # Try to find and connect to the window using pywinauto
        from pywinauto import findwindows

        try:
            # Find all matching windows first
            window_specs = findwindows.find_elements(title_re=f".*{locator}.*", backend="uia")

            if not window_specs:
                # Try by class name if title search failed
                window_specs = findwindows.find_elements(class_name_re=f".*{locator}.*", backend="uia")

            if not window_specs:
                raise WindowNotFound(f"Window '{locator}' not found.")

            # Get the first visible window
            visible_window = None
            for spec in window_specs:
                try:
                    # Connect to each window and check if it's visible
                    app = Application(backend="uia").connect(handle=spec.handle)
                    window = app.window(handle=spec.handle)
                    if window.is_visible():
                        visible_window = window
                        break
                except Exception:
                    continue

            if not visible_window:
                # If no visible window found, use the first one
                app = Application(backend="uia").connect(handle=window_specs[0].handle)
                visible_window = app.window(handle=window_specs[0].handle)

            # Activate the window
            visible_window.set_focus()
            self.library.current_window = visible_window
            self.info(f"Opened window '{locator}'")
        except Exception as e:
            raise WindowNotFound(f"Window '{locator}' not found: {str(e)}")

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

        window.close()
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
        window.set_focus()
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
        window.maximize()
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
        window.minimize()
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
        window.restore()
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
        except (WindowNotFound, ElementNotFound):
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
            window = self.element_finder.find_element(locator)
        return window
