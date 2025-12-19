# -*- coding: utf-8 -*-
"""Base component for PywinautoLibrary keywords."""

from typing import Any, List, Optional

from robot.api import logger
from robot.libraries.BuiltIn import BuiltIn

from ..locators.elementfinder import ElementFinder


class LibraryComponent:
    """Base class for all PywinautoLibrary keyword classes.

    This class provides access to the main library instance and its attributes,
    as well as common functionality like logging and keyword execution.
    """

    def __init__(self, library: Any):
        """Initialize a new LibraryComponent instance.

        Args:
            library: The main PywinautoLibrary instance.
        """
        self.library = library
        self.builtin = BuiltIn()
        self.element_finder = ElementFinder()

    @property
    def timeout(self) -> float:
        """Get the current timeout value.

        Returns:
            The current timeout value in seconds.
        """
        return self.library.timeout

    @property
    def run_on_failure_keyword(self) -> Optional[str]:
        """Get the keyword to run on failure.

        Returns:
            The keyword to run on failure, or None if no keyword is set.
        """
        return self.library.run_on_failure_keyword

    def info(self, msg: str, html: bool = False) -> None:
        """Log an info message.

        Args:
            msg: The message to log.
            html: Whether the message is HTML.
        """
        logger.info(msg, html=html)

    def debug(self, msg: str, html: bool = False) -> None:
        """Log a debug message.

        Args:
            msg: The message to log.
            html: Whether the message is HTML.
        """
        logger.debug(msg, html=html)

    def warn(self, msg: str, html: bool = False) -> None:
        """Log a warning message.

        Args:
            msg: The message to log.
            html: Whether the message is HTML.
        """
        logger.warn(msg, html=html)

    def log_source(self, message: str = "Page source") -> None:
        """Log the current window source.

        Args:
            message: The message to include with the source.
        """
        source = self.library.find_element("ROOT").get_properties()
        logger.info(f"{message}:\n{source}", html=False)

    def run_keyword_on_failure(self) -> None:
        """Run the keyword specified to be run on failure.

        This method is called when a keyword fails.
        """
        if self.run_on_failure_keyword:
            self.builtin.run_keyword(self.run_on_failure_keyword)

    def _get_timeout(self, timeout: Optional[float] = None) -> float:
        """Get the timeout value to use.

        Args:
            timeout: The timeout value to use, or None to use the default.

        Returns:
            The timeout value to use in seconds.
        """
        if timeout is None:
            return self.timeout

        # Handle string timeouts with units (e.g., '5s', '100ms')
        if isinstance(timeout, str):
            timeout = timeout.strip().lower()
            multiplier = 1.0

            # Check for time unit and set multiplier accordingly
            if timeout.endswith("ms"):
                multiplier = 0.001
                timeout = timeout[:-2]
            elif timeout.endswith("s"):
                timeout = timeout[:-1]
            elif timeout.endswith("m"):
                multiplier = 60.0
                timeout = timeout[:-1]
            elif timeout.endswith("h"):
                multiplier = 3600.0
                timeout = timeout[:-1]

            # Convert to float and apply multiplier
            return float(timeout) * multiplier

        # For non-string timeouts, convert to float directly
        return float(timeout)

    def find_element(self, locator: str, root: Optional[Any] = None) -> Any:
        """Find a single UI element based on the given locator.

        Args:
            locator: The locator string to use for finding the element.
            root: The root element to start the search from, or None to use current window.

        Returns:
            The found UI element.
        """
        if root is None:
            root = self.library.current_window
        return self.element_finder.find_element(locator, root)

    def find_elements(self, locator: str, root: Optional[Any] = None) -> List[Any]:
        """Find multiple UI elements based on the given locator.

        Args:
            locator: The locator string to use for finding elements.
            root: The root element to start the search from, or None to use current window.

        Returns:
            A list of found UI elements.
        """
        if root is None:
            root = self.library.current_window
        return self.element_finder.find_elements(locator, root)
