# -*- coding: utf-8 -*-
"""Waiting-related keywords for PywinautoLibrary."""

import time
from typing import Optional, Union

import uiautomation as auto

from robotlibcore import keyword

from ..base import LibraryComponent
from ..errors import ElementNotFound, TimeoutError
from ..locators.elementfinder import ElementFinder


class WaitingKeywords(LibraryComponent):
    """Keywords for waiting for elements and conditions."""

    def __init__(self, library):
        """Initialize WaitingKeywords.

        Args:
            library: The main library instance.
        """
        LibraryComponent.__init__(self, library)
        self.element_finder = ElementFinder()

    @keyword
    def wait_for_element(self, locator: str, timeout: Optional[Union[float, str]] = None) -> None:
        """Wait for an element to exist.

        Args:
            locator: The locator of the element to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the element is not found within the timeout.
        """
        timeout = self._get_timeout(timeout)
        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                element = self.element_finder.find_element(locator, self.library.current_window)
                if element.Exists():
                    self.info(f"Element '{locator}' found after {time.time() - (end_time - timeout):.2f} seconds")
                    return
            except ElementNotFound:
                pass
            time.sleep(0.1)

        raise TimeoutError(f"Element '{locator}' not found within {timeout} seconds")

    @keyword
    def wait_for_element_visible(self, locator: str, timeout: Optional[Union[float, str]] = None) -> None:
        """Wait for an element to be visible.

        Args:
            locator: The locator of the element to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the element is not visible within the timeout.
        """
        timeout = self._get_timeout(timeout)
        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                element = self.element_finder.find_element(locator, self.library.current_window)
                if element.Exists() and element.IsVisible():
                    self.info(f"Element '{locator}' is visible after {time.time() - (end_time - timeout):.2f} seconds")
                    return
            except ElementNotFound:
                pass
            time.sleep(0.1)

        raise TimeoutError(f"Element '{locator}' not visible within {timeout} seconds")

    @keyword
    def wait_for_element_enabled(self, locator: str, timeout: Optional[Union[float, str]] = None) -> None:
        """Wait for an element to be enabled.

        Args:
            locator: The locator of the element to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the element is not enabled within the timeout.
        """
        timeout = self._get_timeout(timeout)
        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                element = self.element_finder.find_element(locator, self.library.current_window)
                if element.Exists() and element.IsEnabled():
                    self.info(f"Element '{locator}' is enabled after {time.time() - (end_time - timeout):.2f} seconds")
                    return
            except ElementNotFound:
                pass
            time.sleep(0.1)

        raise TimeoutError(f"Element '{locator}' not enabled within {timeout} seconds")

    @keyword
    def wait_for_element_not_exists(self, locator: str, timeout: Optional[Union[float, str]] = None) -> None:
        """Wait for an element to not exist.

        Args:
            locator: The locator of the element to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the element still exists within the timeout.
        """
        timeout = self._get_timeout(timeout)
        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                element = self.element_finder.find_element(locator, self.library.current_window)
                if not element.Exists():
                    self.info(f"Element '{locator}' does not exist after {time.time() - (end_time - timeout):.2f} seconds")
                    return
            except ElementNotFound:
                self.info(f"Element '{locator}' does not exist after {time.time() - (end_time - timeout):.2f} seconds")
                return
            time.sleep(0.1)

        raise TimeoutError(f"Element '{locator}' still exists after {timeout} seconds")

    @keyword
    def wait_for_element_not_visible(self, locator: str, timeout: Optional[Union[float, str]] = None) -> None:
        """Wait for an element to not be visible.

        Args:
            locator: The locator of the element to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the element is still visible within the timeout.
        """
        timeout = self._get_timeout(timeout)
        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                element = self.element_finder.find_element(locator, self.library.current_window)
                if element.Exists() and not element.IsVisible():
                    self.info(f"Element '{locator}' is not visible after {time.time() - (end_time - timeout):.2f} seconds")
                    return
            except ElementNotFound:
                self.info(f"Element '{locator}' not found (considered not visible) after {time.time() - (end_time - timeout):.2f} seconds")
                return
            time.sleep(0.1)

        raise TimeoutError(f"Element '{locator}' still visible after {timeout} seconds")

    @keyword
    def wait_for_window(self, locator: str, timeout: Optional[Union[float, str]] = None) -> None:
        """Wait for a window to exist.

        Args:
            locator: The locator of the window to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the window is not found within the timeout.
        """
        timeout = self._get_timeout(timeout)
        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                window = self.element_finder.find_element(locator)
                if window.ControlType == auto.ControlType.WindowControl and window.Exists():
                    self.info(f"Window '{locator}' found after {time.time() - (end_time - timeout):.2f} seconds")
                    return
            except ElementNotFound:
                pass
            time.sleep(0.1)

        raise TimeoutError(f"Window '{locator}' not found within {timeout} seconds")

    @keyword
    def wait_for_window_closed(self, locator: str, timeout: Optional[Union[float, str]] = None) -> None:
        """Wait for a window to be closed.

        Args:
            locator: The locator of the window to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the window is still open within the timeout.
        """
        timeout = self._get_timeout(timeout)
        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                window = self.element_finder.find_element(locator)
                if not window.Exists():
                    self.info(f"Window '{locator}' closed after {time.time() - (end_time - timeout):.2f} seconds")
                    return
            except ElementNotFound:
                self.info(f"Window '{locator}' closed after {time.time() - (end_time - timeout):.2f} seconds")
                return
            time.sleep(0.1)

        raise TimeoutError(f"Window '{locator}' still open after {timeout} seconds")

    @keyword
    def wait_until_page_contains(self, text: str, timeout: Optional[Union[float, str]] = None) -> None:
        """Wait until the page contains the given text.

        Args:
            text: The text to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the text is not found within the timeout.
        """
        timeout = self._get_timeout(timeout)
        end_time = time.time() + timeout

        while time.time() < end_time:
            if self._page_contains_text(text):
                self.info(f"Page contains text '{text}' after {time.time() - (end_time - timeout):.2f} seconds")
                return
            time.sleep(0.1)

        raise TimeoutError(f"Text '{text}' not found on page within {timeout} seconds")

    @keyword
    def wait_until_page_does_not_contain(self, text: str, timeout: Optional[Union[float, str]] = None) -> None:
        """Wait until the page does not contain the given text.

        Args:
            text: The text to wait for.
            timeout: The maximum time to wait in seconds, or None to use the default timeout.

        Raises:
            TimeoutError: If the text is still found within the timeout.
        """
        timeout = self._get_timeout(timeout)
        end_time = time.time() + timeout

        while time.time() < end_time:
            if not self._page_contains_text(text):
                self.info(f"Page does not contain text '{text}' after {time.time() - (end_time - timeout):.2f} seconds")
                return
            time.sleep(0.1)

        raise TimeoutError(f"Text '{text}' still found on page after {timeout} seconds")

    def _page_contains_text(self, text: str) -> bool:
        """Check if the current page contains the given text.

        Args:
            text: The text to check for.

        Returns:
            True if the text is found, False otherwise.
        """
        root = self.library.current_window or auto.GetRootControl()
        try:
            # Find any text element containing the given text
            elements = root.FindAll(auto.TextControl, Depth=-1, NameRegEx=f".*{text}.*")
            return len(elements) > 0
        except Exception:
            return False

    @keyword
    def sleep(self, seconds: float) -> None:
        """Sleep for the given number of seconds.

        Args:
            seconds: The number of seconds to sleep.
        """
        time.sleep(seconds)
        self.info(f"Slept for {seconds} seconds")
