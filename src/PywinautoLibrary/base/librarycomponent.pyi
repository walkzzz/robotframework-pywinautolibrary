from ..locators.elementfinder import ElementFinder as ElementFinder
from _typeshed import Incomplete
from typing import Any

class LibraryComponent:
    """Base class for all PywinautoLibrary keyword classes.

    This class provides access to the main library instance and its attributes,
    as well as common functionality like logging and keyword execution.
    """
    library: Incomplete
    builtin: Incomplete
    element_finder: Incomplete
    def __init__(self, library: Any) -> None:
        """Initialize a new LibraryComponent instance.

        Args:
            library: The main PywinautoLibrary instance.
        """
    @property
    def timeout(self) -> float:
        """Get the current timeout value.

        Returns:
            The current timeout value in seconds.
        """
    @property
    def run_on_failure_keyword(self) -> str | None:
        """Get the keyword to run on failure.

        Returns:
            The keyword to run on failure, or None if no keyword is set.
        """
    def info(self, msg: str, html: bool = False) -> None:
        """Log an info message.

        Args:
            msg: The message to log.
            html: Whether the message is HTML.
        """
    def debug(self, msg: str, html: bool = False) -> None:
        """Log a debug message.

        Args:
            msg: The message to log.
            html: Whether the message is HTML.
        """
    def warn(self, msg: str, html: bool = False) -> None:
        """Log a warning message.

        Args:
            msg: The message to log.
            html: Whether the message is HTML.
        """
    def log_source(self, message: str = 'Page source') -> None:
        """Log the current window source.

        Args:
            message: The message to include with the source.
        """
    def run_keyword_on_failure(self) -> None:
        """Run the keyword specified to be run on failure.

        This method is called when a keyword fails.
        """
    def find_element(self, locator: str, root: Any | None = None) -> Any:
        """Find a single UI element based on the given locator.

        Args:
            locator: The locator string to use for finding the element.
            root: The root element to start the search from, or None to use current window.

        Returns:
            The found UI element.
        """
    def find_elements(self, locator: str, root: Any | None = None) -> list[Any]:
        """Find multiple UI elements based on the given locator.

        Args:
            locator: The locator string to use for finding elements.
            root: The root element to start the search from, or None to use current window.

        Returns:
            A list of found UI elements.
        """
