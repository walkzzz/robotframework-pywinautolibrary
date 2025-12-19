# -*- coding: utf-8 -*-
"""Exception classes for PywinautoLibrary."""


class PywinautoLibraryError(Exception):
    """Base exception class for PywinautoLibrary."""

    pass


class ElementNotFound(PywinautoLibraryError):
    """Raised when an element cannot be found."""

    pass


class ElementNotVisible(PywinautoLibraryError):
    """Raised when an element is not visible."""

    pass


class ElementNotEnabled(PywinautoLibraryError):
    """Raised when an element is not enabled."""

    pass


class TimeoutError(PywinautoLibraryError):
    """Raised when an operation times out."""

    pass


class InvalidLocator(PywinautoLibraryError):
    """Raised when an invalid locator is used."""

    pass


class WindowNotFound(PywinautoLibraryError):
    """Raised when a window cannot be found."""

    pass


class ControlNotFound(PywinautoLibraryError):
    """Raised when a control cannot be found."""

    pass
