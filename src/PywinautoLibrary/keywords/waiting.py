# -*- coding: utf-8 -*-
"""Waiting-related keywords for PywinautoLibrary."""

from typing import Optional, Union

import time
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
                # In pywinauto, if find_element returns, the element exists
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
                if element.is_visible():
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
                if element.is_enabled():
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
                # If we got here, the element still exists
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
                if not element.is_visible():
                    self.info(
                        f"Element '{locator}' is not visible after {time.time() - (end_time - timeout):.2f} seconds"
                    )
                    return
            except ElementNotFound:
                self.info(
                    f"Element '{locator}' not found (considered not visible) after {time.time() - (end_time - timeout):.2f} seconds"
                )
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
                # If we got here, the window exists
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
                # If we got here, the window still exists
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
        root = self.library.current_window
        try:
            if root:
                # If we have a current window, search its descendants for text
                text_elements = root.descendants(control_type="Text")
                for elem in text_elements:
                    try:
                        elem_text = elem.window_text()
                        if text in elem_text:
                            return True
                    except:
                        pass
            else:
                # If no current window, search all top-level windows
                from pywinauto import findwindows
                from pywinauto.application import Application

                windows = findwindows.find_elements()  # type: ignore
                for win_spec in windows:
                    try:
                        app = Application(backend="uia").connect(handle=win_spec.handle)
                        win = app.window(handle=win_spec.handle)
                        text_elements = win.descendants(control_type="Text")
                        for elem in text_elements:
                            try:
                                elem_text = elem.window_text()
                                if text in elem_text:
                                    return True
                            except:
                                pass
                    except:
                        pass
            return False
        except Exception:
            return False

    @keyword
    def sleep(self, seconds: str) -> None:
        """Sleep for the given amount of time.

        Args:
            seconds: The time to sleep, can be a number or a string with units.
                    Examples: 1, 1.5, '1s', '500ms', '1m'
        """
        # Parse the time string if needed
        sleep_seconds = 0.0
        if isinstance(seconds, str):
            # Remove whitespace
            seconds = seconds.strip()

            # Check for units
            if seconds.endswith("ms"):
                # Milliseconds to seconds
                sleep_seconds = float(seconds[:-2]) / 1000.0
            elif seconds.endswith("s"):
                # Seconds
                sleep_seconds = float(seconds[:-1])
            elif seconds.endswith("m"):
                # Minutes to seconds
                sleep_seconds = float(seconds[:-1]) * 60.0
            elif seconds.endswith("h"):
                # Hours to seconds
                sleep_seconds = float(seconds[:-1]) * 3600.0
            else:
                # Assume it's already seconds
                sleep_seconds = float(seconds)
        else:
            # Already a number
            sleep_seconds = float(seconds)

        time.sleep(sleep_seconds)
        self.info(f"Slept for {sleep_seconds} seconds")
