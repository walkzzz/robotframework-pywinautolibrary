from ..base import LibraryComponent as LibraryComponent
from robotlibcore import keyword

class RunOnFailureKeywords(LibraryComponent):
    """Keywords for controlling what happens when a keyword fails."""
    def __init__(self, library) -> None:
        """Initialize RunOnFailureKeywords.

        Args:
            library: The main library instance.
        """
    @keyword
    def register_keyword_to_run_on_failure(self, keyword: str) -> str:
        """Register a keyword to run when a keyword fails.

        Args:
            keyword: The keyword to run on failure, or an empty string to disable.

        Returns:
            The previously registered keyword.
        """
    @keyword
    def get_keyword_to_run_on_failure(self) -> str:
        """Get the keyword that is currently registered to run on failure.

        Returns:
            The keyword currently registered to run on failure.
        """
    @keyword
    def disable_keyword_to_run_on_failure(self) -> str:
        """Disable the keyword that runs on failure.

        Returns:
            The previously registered keyword.
        """
    @keyword
    def enable_keyword_to_run_on_failure(self, keyword: str = 'Capture Page Screenshot') -> str:
        '''Enable the keyword that runs on failure.

        Args:
            keyword: The keyword to run on failure. Defaults to "Capture Page Screenshot".

        Returns:
            The previously registered keyword.
        '''
