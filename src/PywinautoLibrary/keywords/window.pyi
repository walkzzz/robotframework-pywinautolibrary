from ..base import LibraryComponent as LibraryComponent
from ..errors import ElementNotFound as ElementNotFound, WindowNotFound as WindowNotFound
from ..locators.elementfinder import ElementFinder as ElementFinder
from _typeshed import Incomplete
from pywinauto.controls import uiawrapper as uiawrapper
from robotlibcore import keyword

class WindowKeywords(LibraryComponent):
    """Keywords for managing Windows UI windows."""
    element_finder: Incomplete
    def __init__(self, library) -> None:
        """Initialize WindowKeywords.

        Args:
            library: The main library instance.
        """
    @keyword
    def open_window(self, locator: str) -> None:
        """Open a window based on the given locator.

        Args:
            locator: The locator of the window to open.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
    @keyword
    def close_window(self, locator: str = None) -> None:
        """Close a window based on the given locator.

        Args:
            locator: The locator of the window to close, or None to close the current window.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
    @keyword
    def activate_window(self, locator: str) -> None:
        """Activate a window based on the given locator.

        Args:
            locator: The locator of the window to activate.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
    @keyword
    def maximize_window(self, locator: str = None) -> None:
        """Maximize a window.

        Args:
            locator: The locator of the window to maximize, or None to maximize the current window.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
    @keyword
    def minimize_window(self, locator: str = None) -> None:
        """Minimize a window.

        Args:
            locator: The locator of the window to minimize, or None to minimize the current window.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
    @keyword
    def restore_window(self, locator: str = None) -> None:
        """Restore a window from maximized or minimized state.

        Args:
            locator: The locator of the window to restore, or None to restore the current window.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
    @keyword
    def window_should_be_open(self, locator: str) -> None:
        """Verify that a window is open.

        Args:
            locator: The locator of the window to check.

        Raises:
            WindowNotFound: If the window cannot be found.
        """
    @keyword
    def window_should_be_closed(self, locator: str) -> None:
        """Verify that a window is closed.

        Args:
            locator: The locator of the window to check.
        """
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
