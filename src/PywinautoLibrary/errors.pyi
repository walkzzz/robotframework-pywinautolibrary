class PywinautoLibraryError(Exception):
    """Base exception class for PywinautoLibrary."""
class ElementNotFound(PywinautoLibraryError):
    """Raised when an element cannot be found."""
class ElementNotVisible(PywinautoLibraryError):
    """Raised when an element is not visible."""
class ElementNotEnabled(PywinautoLibraryError):
    """Raised when an element is not enabled."""
class TimeoutError(PywinautoLibraryError):
    """Raised when an operation times out."""
class InvalidLocator(PywinautoLibraryError):
    """Raised when an invalid locator is used."""
class WindowNotFound(PywinautoLibraryError):
    """Raised when a window cannot be found."""
class ControlNotFound(PywinautoLibraryError):
    """Raised when a control cannot be found."""
