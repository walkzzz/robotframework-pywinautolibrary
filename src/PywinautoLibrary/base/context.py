# -*- coding: utf-8 -*-
"""Context management for PywinautoLibrary."""

from typing import Any, Dict, Optional


class Context:
    """Context class for managing Windows application contexts.

    This class is responsible for managing the current application context,
    including the current window and any related state.
    """

    def __init__(self):
        """Initialize a new Context instance."""
        self.current_window: Optional[Any] = None
        self.current_app: Optional[Any] = None
        self.context_variables: Dict[str, Any] = {}

    def set_current_window(self, window: Any) -> None:
        """Set the current window.

        Args:
            window: The window to set as current.
        """
        self.current_window = window

    def get_current_window(self) -> Optional[Any]:
        """Get the current window.

        Returns:
            The current window, or None if no window is set.
        """
        return self.current_window

    def set_current_app(self, app: Any) -> None:
        """Set the current application.

        Args:
            app: The application to set as current.
        """
        self.current_app = app

    def get_current_app(self) -> Optional[Any]:
        """Get the current application.

        Returns:
            The current application, or None if no application is set.
        """
        return self.current_app

    def set_variable(self, name: str, value: Any) -> None:
        """Set a context variable.

        Args:
            name: The name of the variable.
            value: The value to set.
        """
        self.context_variables[name] = value

    def get_variable(self, name: str, default: Optional[Any] = None) -> Any:
        """Get a context variable.

        Args:
            name: The name of the variable.
            default: The default value to return if the variable is not set.

        Returns:
            The value of the variable, or the default if the variable is not set.
        """
        return self.context_variables.get(name, default)

    def remove_variable(self, name: str) -> None:
        """Remove a context variable.

        Args:
            name: The name of the variable to remove.
        """
        if name in self.context_variables:
            del self.context_variables[name]

    def clear_variables(self) -> None:
        """Clear all context variables."""
        self.context_variables.clear()

    def reset(self) -> None:
        """Reset the context to its initial state."""
        self.current_window = None
        self.current_app = None
        self.clear_variables()
