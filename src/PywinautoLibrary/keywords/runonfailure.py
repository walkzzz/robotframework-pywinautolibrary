# -*- coding: utf-8 -*-
"""Run-on-failure related keywords for PywinautoLibrary."""

from robotlibcore import keyword

from ..base import LibraryComponent


class RunOnFailureKeywords(LibraryComponent):
    """Keywords for controlling what happens when a keyword fails."""

    def __init__(self, library):
        """Initialize RunOnFailureKeywords.

        Args:
            library: The main library instance.
        """
        LibraryComponent.__init__(self, library)

    @keyword
    def register_keyword_to_run_on_failure(self, keyword: str) -> str:
        """Register a keyword to run when a keyword fails.

        Args:
            keyword: The keyword to run on failure, or an empty string to disable.

        Returns:
            The previously registered keyword.
        """
        old_keyword = self.library.run_on_failure_keyword
        self.library.run_on_failure_keyword = keyword
        self.info(f"Registered keyword '{keyword}' to run on failure (previously: '{old_keyword}')")
        return old_keyword

    @keyword
    def get_keyword_to_run_on_failure(self) -> str:
        """Get the keyword that is currently registered to run on failure.

        Returns:
            The keyword currently registered to run on failure.
        """
        keyword = self.library.run_on_failure_keyword
        self.info(f"Current keyword to run on failure: '{keyword}'")
        return keyword

    @keyword
    def disable_keyword_to_run_on_failure(self) -> str:
        """Disable the keyword that runs on failure.

        Returns:
            The previously registered keyword.
        """
        return self.register_keyword_to_run_on_failure("")

    @keyword
    def enable_keyword_to_run_on_failure(self, keyword: str = "Capture Page Screenshot") -> str:
        """Enable the keyword that runs on failure.

        Args:
            keyword: The keyword to run on failure. Defaults to "Capture Page Screenshot".

        Returns:
            The previously registered keyword.
        """
        return self.register_keyword_to_run_on_failure(keyword)
