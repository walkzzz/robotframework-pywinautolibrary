from ..base import LibraryComponent as LibraryComponent
from ..errors import ElementNotFound as ElementNotFound
from ..locators.elementfinder import ElementFinder as ElementFinder
from _typeshed import Incomplete
from robotlibcore import keyword

class MouseKeywords(LibraryComponent):
    """Keywords for controlling the mouse."""
    element_finder: Incomplete
    def __init__(self, library) -> None:
        """Initialize MouseKeywords.

        Args:
            library: The main library instance.
        """
    @keyword
    def click_mouse_at_coordinates(self, x: int, y: int, button: str = 'left') -> None:
        """Click the mouse at the specified coordinates.

        Args:
            x: The x-coordinate.
            y: The y-coordinate.
            button: The mouse button to click (left, right, middle).
        """
    @keyword
    def double_click_mouse_at_coordinates(self, x: int, y: int, button: str = 'left') -> None:
        """Double-click the mouse at the specified coordinates.

        Args:
            x: The x-coordinate.
            y: The y-coordinate.
            button: The mouse button to double-click (left, right, middle).
        """
    @keyword
    def right_click_mouse_at_coordinates(self, x: int, y: int) -> None:
        """Right-click the mouse at the specified coordinates.

        Args:
            x: The x-coordinate.
            y: The y-coordinate.
        """
    @keyword
    def move_mouse_to_coordinates(self, x: int, y: int) -> None:
        """Move the mouse to the specified coordinates.

        Args:
            x: The x-coordinate.
            y: The y-coordinate.
        """
    @keyword
    def move_mouse_over_element(self, locator: str) -> None:
        """Move the mouse over the specified element.

        Args:
            locator: The locator of the element to move the mouse over.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
    @keyword
    def drag_and_drop(self, source_locator: str, target_locator: str) -> None:
        """Drag an element from the source location to the target location.

        Args:
            source_locator: The locator of the element to drag.
            target_locator: The locator of the target location.

        Raises:
            ElementNotFound: If either element cannot be found.
        """
    @keyword
    def drag_and_drop_by_offset(self, locator: str, x_offset: int, y_offset: int) -> None:
        """Drag an element by the specified offset.

        Args:
            locator: The locator of the element to drag.
            x_offset: The offset in the x-direction.
            y_offset: The offset in the y-direction.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
    @keyword
    def scroll_mouse_wheel(self, clicks: int, locator: str = None) -> None:
        """Scroll the mouse wheel.

        Args:
            clicks: The number of clicks to scroll (positive for up, negative for down).
            locator: The locator of the element to scroll, or None to scroll at the current mouse position.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
