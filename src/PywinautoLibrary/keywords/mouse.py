# -*- coding: utf-8 -*-
"""Mouse-related keywords for PywinautoLibrary."""

import uiautomation as auto

from robotlibcore import keyword

from ..base import LibraryComponent
from ..errors import ElementNotFound
from ..locators.elementfinder import ElementFinder


class MouseKeywords(LibraryComponent):
    """Keywords for controlling the mouse."""

    def __init__(self, library):
        """Initialize MouseKeywords.

        Args:
            library: The main library instance.
        """
        LibraryComponent.__init__(self, library)
        self.element_finder = ElementFinder()

    @keyword
    def click_mouse_at_coordinates(self, x: int, y: int, button: str = "left") -> None:
        """Click the mouse at the specified coordinates.

        Args:
            x: The x-coordinate.
            y: The y-coordinate.
            button: The mouse button to click (left, right, middle).
        """
        button_map = {
            "left": auto.MouseButton.Left,
            "right": auto.MouseButton.Right,
            "middle": auto.MouseButton.Middle,
        }
        mouse_button = button_map.get(button.lower(), auto.MouseButton.Left)
        auto.Click(x, y, button=mouse_button)
        self.info(f"Clicked mouse {button} button at coordinates ({x}, {y})")

    @keyword
    def double_click_mouse_at_coordinates(self, x: int, y: int, button: str = "left") -> None:
        """Double-click the mouse at the specified coordinates.

        Args:
            x: The x-coordinate.
            y: The y-coordinate.
            button: The mouse button to double-click (left, right, middle).
        """
        button_map = {
            "left": auto.MouseButton.Left,
            "right": auto.MouseButton.Right,
            "middle": auto.MouseButton.Middle,
        }
        mouse_button = button_map.get(button.lower(), auto.MouseButton.Left)
        auto.DoubleClick(x, y, button=mouse_button)
        self.info(f"Double-clicked mouse {button} button at coordinates ({x}, {y})")

    @keyword
    def right_click_mouse_at_coordinates(self, x: int, y: int) -> None:
        """Right-click the mouse at the specified coordinates.

        Args:
            x: The x-coordinate.
            y: The y-coordinate.
        """
        auto.RightClick(x, y)
        self.info(f"Right-clicked mouse at coordinates ({x}, {y})")

    @keyword
    def move_mouse_to_coordinates(self, x: int, y: int) -> None:
        """Move the mouse to the specified coordinates.

        Args:
            x: The x-coordinate.
            y: The y-coordinate.
        """
        auto.MoveTo(x, y)
        self.info(f"Moved mouse to coordinates ({x}, {y})")

    @keyword
    def move_mouse_over_element(self, locator: str) -> None:
        """Move the mouse over the specified element.

        Args:
            locator: The locator of the element to move the mouse over.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        rect = element.BoundingRectangle
        center_x = rect.left + rect.width // 2
        center_y = rect.top + rect.height // 2
        auto.MoveTo(center_x, center_y)
        self.info(f"Moved mouse over element '{locator}'")

    @keyword
    def drag_and_drop(self, source_locator: str, target_locator: str) -> None:
        """Drag an element from the source location to the target location.

        Args:
            source_locator: The locator of the element to drag.
            target_locator: The locator of the target location.

        Raises:
            ElementNotFound: If either element cannot be found.
        """
        # Get source element center
        source = self.element_finder.find_element(source_locator, self.library.current_window)
        if not source.Exists():
            raise ElementNotFound(f"Source element '{source_locator}' does not exist.")
        source_rect = source.BoundingRectangle
        source_x = source_rect.left + source_rect.width // 2
        source_y = source_rect.top + source_rect.height // 2

        # Get target element center
        target = self.element_finder.find_element(target_locator, self.library.current_window)
        if not target.Exists():
            raise ElementNotFound(f"Target element '{target_locator}' does not exist.")
        target_rect = target.BoundingRectangle
        target_x = target_rect.left + target_rect.width // 2
        target_y = target_rect.top + target_rect.height // 2

        # Perform drag and drop
        auto.DragDrop(source_x, source_y, target_x, target_y)
        self.info(f"Dragged element '{source_locator}' to '{target_locator}'")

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
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        rect = element.BoundingRectangle
        start_x = rect.left + rect.width // 2
        start_y = rect.top + rect.height // 2
        end_x = start_x + x_offset
        end_y = start_y + y_offset
        auto.DragDrop(start_x, start_y, end_x, end_y)
        self.info(f"Dragged element '{locator}' by offset ({x_offset}, {y_offset})")

    @keyword
    def scroll_mouse_wheel(self, clicks: int, locator: str = None) -> None:
        """Scroll the mouse wheel.

        Args:
            clicks: The number of clicks to scroll (positive for up, negative for down).
            locator: The locator of the element to scroll, or None to scroll at the current mouse position.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
        if locator:
            element = self.element_finder.find_element(locator, self.library.current_window)
            if not element.Exists():
                raise ElementNotFound(f"Element '{locator}' does not exist.")
            rect = element.BoundingRectangle
            x = rect.left + rect.width // 2
            y = rect.top + rect.height // 2
            auto.Scroll(x, y, clicks)
        else:
            auto.Scroll(clicks=clicks)
        self.info(f"Scrolled mouse wheel {clicks} clicks")
