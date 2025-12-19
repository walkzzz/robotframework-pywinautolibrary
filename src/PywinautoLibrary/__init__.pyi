from _typeshed import Incomplete
from robotlibcore import DynamicCore
from typing import Any

__version__: str

class PywinautoLibrary(DynamicCore):
    """Windows UI automation library for Robot Framework.

    PywinautoLibrary is a Robot Framework library for automating Windows UI
    applications using the uiautomation library.
    """
    ROBOT_LIBRARY_SCOPE: str
    ROBOT_LIBRARY_VERSION = __version__
    ROBOT_LISTENER_API_VERSION: int
    timeout: Incomplete
    run_on_failure_keyword: Incomplete
    context: Incomplete
    keyword_collections: Incomplete
    def __init__(self, timeout: float = 10.0, run_on_failure: str = 'Capture Page Screenshot') -> None:
        """Initialize PywinautoLibrary.

        Args:
            timeout: Default timeout for waiting operations in seconds.
            run_on_failure: Keyword to run when a keyword fails.
        """
    @property
    def current_window(self) -> Any:
        """Get the current window.

        Returns:
            The current window, or None if no window is set.
        """
    @current_window.setter
    def current_window(self, window: Any) -> None:
        """Set the current window.

        Args:
            window: The window to set as current.
        """
    @property
    def current_app(self) -> Any:
        """Get the current application.

        Returns:
            The current application, or None if no application is set.
        """
    @current_app.setter
    def current_app(self, app: Any) -> None:
        """Set the current application.

        Args:
            app: The application to set as current.
        """
    def run_keyword(self, name: str, args: tuple[Any, ...], kwargs: dict) -> Any:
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
    def get_keyword_tags(self, name: str) -> list[str]:
        """Get the tags for a keyword.

        Args:
            name: The name of the keyword.

        Returns:
            A list of tags for the keyword.
        """
    def get_keyword_documentation(self, name: str) -> str:
        """Get the documentation for a keyword.

        Args:
            name: The name of the keyword.

        Returns:
            The documentation for the keyword.
        """
    def close(self) -> None:
        """Close the library and clean up resources.

        This method is called by Robot Framework when the test suite ends.
        """
    def run_on_failure(self, keyword: str) -> None:
        """Set the keyword to run when a keyword fails.

        Args:
            keyword: The keyword to run on failure, or an empty string to disable.
        """
