from ..errors import ElementNotFound as ElementNotFound, InvalidLocator as InvalidLocator
from _typeshed import Incomplete
from pywinauto.controls import uiawrapper as uiawrapper
from typing import Any

class ElementFinder:
    """Class for finding Windows UI elements using various locator strategies.

    This class provides methods to find UI elements based on different
    locator strategies, such as name, class name, ID, path, etc.
    """
    strategies: Incomplete
    def __init__(self) -> None:
        """Initialize a new ElementFinder instance."""
    def find_element(self, locator: str, root: Any | None = None) -> Any:
        """Find a single UI element based on the given locator.

        Args:
            locator: The locator string to use for finding the element.
            root: The root element to start the search from, or None to use desktop.

        Returns:
            The found UI element.

        Raises:
            ElementNotFound: If no element is found matching the locator.
            InvalidLocator: If the locator format is invalid.
        """
    def find_elements(self, locator: str, root: Any | None = None) -> list[Any]:
        """Find multiple UI elements based on the given locator.

        Args:
            locator: The locator string to use for finding elements.
            root: The root element to start the search from, or None to use desktop.

        Returns:
            A list of found UI elements.

        Raises:
            InvalidLocator: If the locator format is invalid.
        """
