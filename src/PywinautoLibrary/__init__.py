# -*- coding: utf-8 -*-
"""PywinautoLibrary - Windows UI automation library for Robot Framework."""

from typing import Any, List, Optional, Tuple

from robotlibcore import DynamicCore

from .base import Context
from .errors import PywinautoLibraryError
from .keywords import (
    ControlKeywords,
    KeyboardKeywords,
    MouseKeywords,
    RunOnFailureKeywords,
    ScreenshotKeywords,
    WaitingKeywords,
    WindowKeywords,
)

__version__ = "0.1.0"


class PywinautoLibrary(DynamicCore):
    """Windows UI automation library for Robot Framework.

    PywinautoLibrary is a Robot Framework library for automating Windows UI
    applications using the uiautomation library.
    """

    ROBOT_LIBRARY_SCOPE = "GLOBAL"
    ROBOT_LIBRARY_VERSION = __version__
    ROBOT_LISTENER_API_VERSION = 2

    def __init__(self, timeout: float = 10.0, run_on_failure: str = "Capture Page Screenshot"):
        """Initialize PywinautoLibrary.

        Args:
            timeout: Default timeout for waiting operations in seconds.
            run_on_failure: Keyword to run when a keyword fails.
        """
        self.timeout = timeout
        self.run_on_failure_keyword = run_on_failure
        self.context = Context()
        self._running_on_failure_routine = False

        # Initialize keyword collections
        self.keyword_collections = [
            WindowKeywords(self),
            ControlKeywords(self),
            MouseKeywords(self),
            KeyboardKeywords(self),
            WaitingKeywords(self),
            ScreenshotKeywords(self),
            RunOnFailureKeywords(self),
        ]

        # Register keyword collections with DynamicCore
        DynamicCore.__init__(self, self.keyword_collections)

    @property
    def current_window(self) -> Any:
        """Get the current window.

        Returns:
            The current window, or None if no window is set.
        """
        return self.context.get_current_window()

    @current_window.setter
    def current_window(self, window: Any) -> None:
        """Set the current window.

        Args:
            window: The window to set as current.
        """
        self.context.set_current_window(window)

    @property
    def current_app(self) -> Any:
        """Get the current application.

        Returns:
            The current application, or None if no application is set.
        """
        return self.context.get_current_app()

    @current_app.setter
    def current_app(self, app: Any) -> None:
        """Set the current application.

        Args:
            app: The application to set as current.
        """
        self.context.set_current_app(app)

    def run_keyword(self, name: str, args: Tuple[Any, ...], kwargs: dict) -> Any:
        """Run a keyword.

        This method overrides the DynamicCore.run_keyword method to add
        failure handling.

        Args:
            name: The name of the keyword to run.
            args: The positional arguments to pass to the keyword.
            kwargs: The keyword arguments to pass to the keyword.

        Returns:
            The result of the keyword execution.

        Raises:
            PywinautoLibraryError: If the keyword execution fails.
        """
        try:
            return DynamicCore.run_keyword(self, name, args, kwargs)
        except Exception as error:
            if self.run_on_failure_keyword and not self._running_on_failure_routine:
                self._running_on_failure_routine = True
                try:
                    DynamicCore.run_keyword(self, self.run_on_failure_keyword, (), {})
                except Exception:
                    pass
                finally:
                    self._running_on_failure_routine = False
            raise PywinautoLibraryError(f"Keyword '{name}' failed: {error}")

    def get_keyword_tags(self, name: str) -> List[str]:
        """Get the tags for a keyword.

        Args:
            name: The name of the keyword.

        Returns:
            A list of tags for the keyword.
        """
        return DynamicCore.get_keyword_tags(self, name)

    def get_keyword_documentation(self, name: str) -> str:
        """Get the documentation for a keyword.

        Args:
            name: The name of the keyword.

        Returns:
            The documentation for the keyword.
        """
        return DynamicCore.get_keyword_documentation(self, name)

    def close(self) -> None:
        """Close the library and clean up resources.

        This method is called by Robot Framework when the test suite ends.
        """
        self.context.reset()

    def run_on_failure(self, keyword: str) -> None:
        """Set the keyword to run when a keyword fails.

        Args:
            keyword: The keyword to run on failure, or an empty string to disable.
        """
        self.run_on_failure_keyword = keyword
