# -*- coding: utf-8 -*-
"""Control-related keywords for PywinautoLibrary."""

import uiautomation as auto

from robotlibcore import keyword

from ..base import LibraryComponent
from ..errors import ElementNotFound, ElementNotEnabled, ElementNotVisible
from ..locators.elementfinder import ElementFinder


class ControlKeywords(LibraryComponent):
    """Keywords for interacting with Windows UI controls."""

    def __init__(self, library):
        """Initialize ControlKeywords.

        Args:
            library: The main library instance.
        """
        LibraryComponent.__init__(self, library)
        self.element_finder = ElementFinder()

    @keyword
    def click_element(self, locator: str) -> None:
        """Click an element based on the given locator.

        Args:
            locator: The locator of the element to click.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        if not element.IsEnabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")
        element.Click()
        self.info(f"Clicked element '{locator}'")

    @keyword
    def double_click_element(self, locator: str) -> None:
        """Double-click an element based on the given locator.

        Args:
            locator: The locator of the element to double-click.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        if not element.IsEnabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")
        element.DoubleClick()
        self.info(f"Double-clicked element '{locator}'")

    @keyword
    def right_click_element(self, locator: str) -> None:
        """Right-click an element based on the given locator.

        Args:
            locator: The locator of the element to right-click.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        element.RightClick()
        self.info(f"Right-clicked element '{locator}'")

    @keyword
    def input_text(self, locator: str, text: str) -> None:
        """Input text into an element based on the given locator.

        Args:
            locator: The locator of the element to input text into.
            text: The text to input.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        if not element.IsEnabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")
        element.SetValue(text)
        self.info(f"Input text '{text}' into element '{locator}'")

    @keyword
    def clear_text(self, locator: str) -> None:
        """Clear text from an element based on the given locator.

        Args:
            locator: The locator of the element to clear text from.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        if not element.IsEnabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")
        element.SetValue("")
        self.info(f"Cleared text from element '{locator}'")

    @keyword
    def get_text(self, locator: str) -> str:
        """Get the text from an element based on the given locator.

        Args:
            locator: The locator of the element to get text from.

        Returns:
            The text from the element.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        text = element.Name
        self.info(f"Got text '{text}' from element '{locator}'")
        return text

    @keyword
    def get_element_attribute(self, locator: str, attribute: str) -> str:
        """Get an attribute from an element based on the given locator.

        Args:
            locator: The locator of the element to get the attribute from.
            attribute: The name of the attribute to get.

        Returns:
            The value of the attribute.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        # In uiautomation, we can access properties directly
        attribute_value = getattr(element, attribute, "")
        self.info(f"Got attribute '{attribute}' with value '{attribute_value}' from element '{locator}'")
        return attribute_value

    @keyword
    def element_should_exist(self, locator: str) -> None:
        """Verify that an element exists.

        Args:
            locator: The locator of the element to check.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        self.info(f"Verified element '{locator}' exists")

    @keyword
    def element_should_not_exist(self, locator: str) -> None:
        """Verify that an element does not exist.

        Args:
            locator: The locator of the element to check.
        """
        try:
            element = self.element_finder.find_element(locator, self.library.current_window)
            if element.Exists():
                raise AssertionError(f"Element '{locator}' exists but should not.")
        except ElementNotFound:
            self.info(f"Verified element '{locator}' does not exist")

    @keyword
    def element_should_be_visible(self, locator: str) -> None:
        """Verify that an element is visible.

        Args:
            locator: The locator of the element to check.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotVisible: If the element is not visible.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        if not element.IsVisible():
            raise ElementNotVisible(f"Element '{locator}' is not visible.")
        self.info(f"Verified element '{locator}' is visible")

    @keyword
    def element_should_be_enabled(self, locator: str) -> None:
        """Verify that an element is enabled.

        Args:
            locator: The locator of the element to check.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        if not element.IsEnabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")
        self.info(f"Verified element '{locator}' is enabled")

    @keyword
    def select_checkbox(self, locator: str) -> None:
        """Select a checkbox based on the given locator.

        Args:
            locator: The locator of the checkbox to select.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        if not element.IsEnabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")
        if not element.IsToggleOn():
            element.Click()
        self.info(f"Selected checkbox '{locator}'")

    @keyword
    def deselect_checkbox(self, locator: str) -> None:
        """Deselect a checkbox based on the given locator.

        Args:
            locator: The locator of the checkbox to deselect.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        if not element.IsEnabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")
        if element.IsToggleOn():
            element.Click()
        self.info(f"Deselected checkbox '{locator}'")

    @keyword
    def checkbox_should_be_selected(self, locator: str) -> None:
        """Verify that a checkbox is selected.

        Args:
            locator: The locator of the checkbox to check.

        Raises:
            ElementNotFound: If the element cannot be found.
            AssertionError: If the checkbox is not selected.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        if not element.IsToggleOn():
            raise AssertionError(f"Checkbox '{locator}' is not selected.")
        self.info(f"Verified checkbox '{locator}' is selected")

    @keyword
    def checkbox_should_not_be_selected(self, locator: str) -> None:
        """Verify that a checkbox is not selected.

        Args:
            locator: The locator of the checkbox to check.

        Raises:
            ElementNotFound: If the element cannot be found.
            AssertionError: If the checkbox is selected.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        if element.IsToggleOn():
            raise AssertionError(f"Checkbox '{locator}' is selected.")
        self.info(f"Verified checkbox '{locator}' is not selected")

    @keyword
    def select_radio_button(self, locator: str) -> None:
        """Select a radio button based on the given locator.

        Args:
            locator: The locator of the radio button to select.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        if not element.IsEnabled():
            raise ElementNotEnabled(f"Element '{locator}' is not enabled.")
        if not element.IsToggleOn():
            element.Click()
        self.info(f"Selected radio button '{locator}'")

    @keyword
    def radio_button_should_be_selected(self, locator: str) -> None:
        """Verify that a radio button is selected.

        Args:
            locator: The locator of the radio button to check.

        Raises:
            ElementNotFound: If the element cannot be found.
            AssertionError: If the radio button is not selected.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        if not element.Exists():
            raise ElementNotFound(f"Element '{locator}' does not exist.")
        if not element.IsToggleOn():
            raise AssertionError(f"Radio button '{locator}' is not selected.")
        self.info(f"Verified radio button '{locator}' is selected")

    @keyword
    def find_element(self, locator: str) -> auto.Control:
        """Find an element based on the given locator.

        Args:
            locator: The locator of the element to find.

        Returns:
            The found element.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
        element = self.element_finder.find_element(locator, self.library.current_window)
        self.info(f"Found element '{locator}'")
        return element
