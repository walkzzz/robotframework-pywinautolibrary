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
        """Wait for an element to exist.

        Args:
            locator: The locator of the element to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the element is not found within the timeout.
        """
    @keyword
    def wait_for_element_visible(self, locator: str, timeout: float | str | None = None) -> None:
        """Wait for an element to be visible.

        Args:
            locator: The locator of the element to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the element is not visible within the timeout.
        """
    @keyword
    def wait_for_element_enabled(self, locator: str, timeout: float | str | None = None) -> None:
        """Wait for an element to be enabled.

        Args:
            locator: The locator of the element to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the element is not enabled within the timeout.
        """
    @keyword
    def wait_for_element_not_exists(self, locator: str, timeout: float | str | None = None) -> None:
        """Wait for an element to not exist.

        Args:
            locator: The locator of the element to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the element still exists within the timeout.
        """
    @keyword
    def wait_for_element_not_visible(self, locator: str, timeout: float | str | None = None) -> None:
        """Wait for an element to not be visible.

        Args:
            locator: The locator of the element to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the element is still visible within the timeout.
        """
    @keyword
    def wait_for_window(self, locator: str, timeout: float | str | None = None) -> None:
        """Wait for a window to exist.

        Args:
            locator: The locator of the window to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the window is not found within the timeout.
        """
    @keyword
    def wait_for_window_closed(self, locator: str, timeout: float | str | None = None) -> None:
        """Wait for a window to be closed.

        Args:
            locator: The locator of the window to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the window is still open within the timeout.
        """
    @keyword
    def wait_until_page_contains(self, text: str, timeout: float | str | None = None) -> None:
        """Wait until the page contains the given text.

        Args:
            text: The text to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the text is not found within the timeout.
        """
    @keyword
    def wait_until_page_does_not_contain(self, text: str, timeout: float | str | None = None) -> None:
        """Wait until the page does not contain the given text.

        Args:
            text: The text to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the text is still found within the timeout.
        """
    @keyword
    def sleep(self, seconds: str) -> None:
        """Sleep for the given amount of time.

        Args:
            seconds: The time to sleep, can be a number or a string with units.
                    Examples: 1, 1.5, '1s', '500ms', '1m'
        """
