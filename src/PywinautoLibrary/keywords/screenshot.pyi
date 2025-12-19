from ..base import LibraryComponent as LibraryComponent
from ..errors import ElementNotFound as ElementNotFound
from ..locators.elementfinder import ElementFinder as ElementFinder
from _typeshed import Incomplete
from pywinauto.controls import uiawrapper as uiawrapper
from robotlibcore import keyword

class ScreenshotKeywords(LibraryComponent):
    """Keywords for taking screenshots."""
    element_finder: Incomplete
    def __init__(self, library) -> None:
        """Initialize ScreenshotKeywords.

        Args:
            library: The main library instance.
        """
    @keyword
    def capture_page_screenshot(self, filename: str | None = None) -> str:
        """Capture a screenshot of the current window.

        Args:
            filename: The filename to save the screenshot as. If None, a timestamped filename will be used.

        Returns:
            The path to the saved screenshot.
        """
    @keyword
    def capture_element_screenshot(self, locator: str, filename: str | None = None) -> str:
        """Capture a screenshot of a specific element.

        Args:
            locator: The locator of the element to capture.
            filename: The filename to save the screenshot as. If None, a timestamped filename will be used.

        Returns:
            The path to the saved screenshot.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
    @keyword
    def capture_screenshot(self, filename: str | None = None) -> str:
        """Capture a screenshot of the entire screen.

        Args:
            filename: The filename to save the screenshot as. If None, a timestamped filename will be used.

        Returns:
            The path to the saved screenshot.
        """
