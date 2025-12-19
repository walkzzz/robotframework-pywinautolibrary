from ..base import LibraryComponent as LibraryComponent
from ..errors import ElementNotEnabled as ElementNotEnabled, ElementNotFound as ElementNotFound, ElementNotVisible as ElementNotVisible, PywinautoLibraryError as PywinautoLibraryError
from ..locators.elementfinder import ElementFinder as ElementFinder
from _typeshed import Incomplete
from robotlibcore import keyword

class ControlKeywords(LibraryComponent):
    """Keywords for interacting with Windows UI controls."""
    element_finder: Incomplete
    def __init__(self, library) -> None:
        """Initialize ControlKeywords.

        Args:
            library: The main library instance.
        """
    @keyword
    def click_element(self, locator: str) -> None:
        """Click an element based on the given locator.

        Args:
            locator: The locator of the element to click.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
    @keyword
    def double_click_element(self, locator: str) -> None:
        """Double-click an element based on the given locator.

        Args:
            locator: The locator of the element to double-click.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
    @keyword
    def right_click_element(self, locator: str) -> None:
        """Right-click an element based on the given locator.

        Args:
            locator: The locator of the element to right-click.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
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
    @keyword
    def clear_text(self, locator: str) -> None:
        """Clear text from an element based on the given locator.

        Args:
            locator: The locator of the element to clear text from.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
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
    @keyword
    def element_should_exist(self, locator: str) -> None:
        """Verify that an element exists.

        Args:
            locator: The locator of the element to check.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
    @keyword
    def element_should_not_exist(self, locator: str) -> None:
        """Verify that an element does not exist.

        Args:
            locator: The locator of the element to check.
        """
    @keyword
    def element_should_be_visible(self, locator: str) -> None:
        """Verify that an element is visible.

        Args:
            locator: The locator of the element to check.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotVisible: If the element is not visible.
        """
    @keyword
    def element_should_be_enabled(self, locator: str) -> None:
        """Verify that an element is enabled.

        Args:
            locator: The locator of the element to check.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
    @keyword
    def select_checkbox(self, locator: str) -> None:
        """Select a checkbox based on the given locator.

        Args:
            locator: The locator of the checkbox to select.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
    @keyword
    def deselect_checkbox(self, locator: str) -> None:
        """Deselect a checkbox based on the given locator.

        Args:
            locator: The locator of the checkbox to deselect.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
    @keyword
    def checkbox_should_be_selected(self, locator: str) -> None:
        """Verify that a checkbox is selected.

        Args:
            locator: The locator of the checkbox to check.

        Raises:
            ElementNotFound: If the element cannot be found.
            AssertionError: If the checkbox is not selected.
        """
    @keyword
    def checkbox_should_not_be_selected(self, locator: str) -> None:
        """Verify that a checkbox is not selected.

        Args:
            locator: The locator of the checkbox to check.

        Raises:
            ElementNotFound: If the element cannot be found.
            AssertionError: If the checkbox is selected.
        """
    @keyword
    def select_radio_button(self, locator: str) -> None:
        """Select a radio button based on the given locator.

        Args:
            locator: The locator of the radio button to select.

        Raises:
            ElementNotFound: If the element cannot be found.
            ElementNotEnabled: If the element is not enabled.
        """
    @keyword
    def radio_button_should_be_selected(self, locator: str) -> None:
        """Verify that a radio button is selected.

        Args:
            locator: The locator of the radio button to check.

        Raises:
            ElementNotFound: If the element cannot be found.
            AssertionError: If the radio button is not selected.
        """
    @keyword
    def find_element(self, locator: str) -> any:
        """Find an element based on the given locator.

        Args:
            locator: The locator of the element to find.

        Returns:
            The found element.

        Raises:
            ElementNotFound: If the element cannot be found.
        """
