# -*- coding: utf-8 -*-
"""Element finding functionality for PywinautoLibrary."""

from typing import Any, List, Optional, Union

from pywinauto import Application, findwindows
from pywinauto.controls import uiawrapper

from ..errors import ElementNotFound, InvalidLocator


class ElementFinder:
    """Class for finding Windows UI elements using various locator strategies.

    This class provides methods to find UI elements based on different
    locator strategies, such as name, class name, ID, path, etc.
    """

    def __init__(self):
        """Initialize a new ElementFinder instance."""
        self.strategies = {
            "name": self._find_by_name,
            "class_name": self._find_by_class_name,
            "id": self._find_by_id,
            "path": self._find_by_path,
            "name_re": self._find_by_name_re,
            "class_name_re": self._find_by_class_name_re,
            "automation_id": self._find_by_automation_id,
            "control_type": self._find_by_control_type,
        }

    def find_element(self, locator: str, root: Optional[Any] = None) -> Any:
        """Find a single UI element based on the given locator.

        Args:
            locator: The locator string to use for finding the element.
            root: The root element to start the search from, or None to use desktop.

        Returns:
            The found UI element.

        Raises:
            ElementNotFound: If no element is found matching the locator.
            InvalidLocator: If the locator format is invalid.
        """
        # Parse the locator
        strategy, locator_value = self._parse_locator(locator)

        # Try to find the element
        elements = self.strategies[strategy](root, locator_value)

        if not elements:
            raise ElementNotFound(f"Element with locator '{locator}' not found.")

        return elements[0]

    def find_elements(self, locator: str, root: Optional[Any] = None) -> List[Any]:
        """Find multiple UI elements based on the given locator.

        Args:
            locator: The locator string to use for finding elements.
            root: The root element to start the search from, or None to use desktop.

        Returns:
            A list of found UI elements.

        Raises:
            InvalidLocator: If the locator format is invalid.
        """
        # Parse the locator
        strategy, locator_value = self._parse_locator(locator)

        # Find all matching elements
        return self.strategies[strategy](root, locator_value)

    def _parse_locator(self, locator: str) -> tuple:
        """Parse a locator string into a strategy and locator value.

        Args:
            locator: The locator string to parse.

        Returns:
            A tuple containing the strategy name and locator value.

        Raises:
            InvalidLocator: If the locator format is invalid.
        """
        if not locator:
            raise InvalidLocator("Locator cannot be empty.")

        # Check for explicit strategy (e.g., "name:Button1")
        if ":" in locator:
            strategy, value = locator.split(":", 1)
            strategy = strategy.strip().lower()
            value = value.strip()

            if strategy not in self.strategies:
                raise InvalidLocator(f"Invalid locator strategy '{strategy}'.")

            return strategy, value

        # Default strategy is name
        return "name", locator

    def _find_by_name(self, root: Any, name: str) -> List[Any]:
        """Find elements by name, class name, or other attributes.

        Args:
            root: The root element to start the search from, or None to use desktop.
            name: The name or class name to search for.

        Returns:
            A list of elements matching the given criteria.
        """
        elements = []
        seen_handles = set()  # Define seen_handles at the beginning

        try:
            if root:
                # Special handling for common elements like Notepad's edit control
                if name == "Edit":
                    # Try common edit control class names
                    edit_class_names = ["Edit", "RichEdit", "RichEditD2DPT", "NotepadTextBox"]
                    for cls_name in edit_class_names:
                        try:
                            # First try direct children
                            found_elements = root.children(class_name=cls_name)
                            for elem in found_elements:
                                if elem.handle not in seen_handles:
                                    seen_handles.add(elem.handle)
                                    elements.append(elem)

                            # Try descendants
                            found_elements = root.descendants(class_name=cls_name)
                            for elem in found_elements:
                                if elem.handle not in seen_handles:
                                    seen_handles.add(elem.handle)
                                    elements.append(elem)
                        except Exception as e:
                            # Log the error for debugging
                            from robot.api import logger

                            logger.debug(f"Error searching for edit control with class '{cls_name}': {str(e)}")
                            continue

                # If still not found, use the standard search
                if not elements:
                    # Try by title
                    try:
                        title_elements = root.descendants(title=name)
                        for elem in title_elements:
                            if elem.handle not in seen_handles:
                                seen_handles.add(elem.handle)
                                elements.append(elem)
                    except Exception as e:
                        from robot.api import logger

                        logger.debug(f"Error searching by title '{name}': {str(e)}")

                    # Try by class name
                    try:
                        class_elements = root.descendants(class_name=name)
                        for elem in class_elements:
                            if elem.handle not in seen_handles:
                                seen_handles.add(elem.handle)
                                elements.append(elem)
                    except Exception as e:
                        from robot.api import logger

                        logger.debug(f"Error searching by class name '{name}': {str(e)}")
            else:
                # Search all windows if no root is provided
                for window in findwindows.find_elements():  # type: ignore
                    try:
                        app = Application(backend="uia").connect(handle=window.handle)
                        win = app.window(handle=window.handle)

                        # Try by title
                        try:
                            title_elements = win.descendants(title=name)
                            for elem in title_elements:
                                if elem.handle not in seen_handles:
                                    seen_handles.add(elem.handle)
                                    elements.append(elem)
                        except Exception as e:
                            from robot.api import logger

                            logger.debug(f"Error searching by title '{name}' in window {window.handle}: {str(e)}")

                        # Try by class name
                        try:
                            class_elements = win.descendants(class_name=name)
                            for elem in class_elements:
                                if elem.handle not in seen_handles:
                                    seen_handles.add(elem.handle)
                                    elements.append(elem)
                        except Exception as e:
                            from robot.api import logger

                            logger.debug(f"Error searching by class name '{name}' in window {window.handle}: {str(e)}")
                    except Exception as e:
                        from robot.api import logger

                        logger.debug(f"Error connecting to window {window.handle}: {str(e)}")
                        continue
        except Exception as e:
            from robot.api import logger

            logger.debug(f"Unexpected error in _find_by_name: {str(e)}")

        return elements

    def _find_by_class_name(self, root: Any, class_name: str) -> List[Any]:
        """Find elements by class name.

        Args:
            root: The root element to start the search from, or None to use desktop.
            class_name: The class name to search for.

        Returns:
            A list of elements with the given class name.
        """
        try:
            if root:
                # If we have a root, search its descendants
                elements = root.descendants(class_name=class_name)
            else:
                # Otherwise, search all top-level windows and their descendants
                elements = []
                for window in findwindows.find_elements():  # type: ignore
                    try:
                        app = Application(backend="uia").connect(handle=window.handle)
                        win = app.window(handle=window.handle)
                        elements.extend(win.descendants(class_name=class_name))
                    except:
                        pass
            return elements
        except Exception:
            return []

    def _find_by_id(self, root: Any, id_value: str) -> List[Any]:
        """Find elements by ID.

        Args:
            root: The root element to start the search from, or None to use desktop.
            id_value: The ID to search for.

        Returns:
            A list of elements with the given ID.
        """
        # In pywinauto, ID is typically the automation ID
        return self._find_by_automation_id(root, id_value)

    def _is_descendant(self, element: Any, ancestor: Any) -> bool:
        """Check if an element is a descendant of another element.

        Args:
            element: The element to check.
            ancestor: The potential ancestor.

        Returns:
            True if element is a descendant of ancestor, False otherwise.
        """
        if element == ancestor:
            return True

        try:
            parent = element.parent()
            while parent:
                if parent == ancestor:
                    return True
                parent = parent.parent()
        except Exception:
            pass
        return False

    def _find_by_path(self, root: Any, path: str) -> List[Any]:
        """Find elements by full path.

        Args:
            root: The root element to start the search from.
            path: The full path to the element.

        Returns:
            A list containing the element at the given path, or an empty list if not found.
        """
        # Pywinauto doesn't support XPath-like paths natively
        # This is a placeholder implementation
        return []

    def _find_by_name_re(self, root: Any, pattern: str) -> List[Any]:
        """Find elements by name using regular expression.

        Args:
            root: The root element to start the search from, or None to use desktop.
            pattern: The regular expression pattern to match against element names.

        Returns:
            A list of elements with names matching the pattern.
        """
        try:
            if root:
                # If we have a root, search its descendants
                elements = root.descendants(title_re=pattern)
            else:
                # Otherwise, search all top-level windows and their descendants
                elements = []
                for window in findwindows.find_elements():  # type: ignore
                    try:
                        app = Application(backend="uia").connect(handle=window.handle)
                        win = app.window(handle=window.handle)
                        elements.extend(win.descendants(title_re=pattern))
                    except:
                        pass
            return elements
        except Exception:
            return []

    def _find_by_class_name_re(self, root: Any, pattern: str) -> List[Any]:
        """Find elements by class name using regular expression.

        Args:
            root: The root element to start the search from, or None to use desktop.
            pattern: The regular expression pattern to match against class names.

        Returns:
            A list of elements with class names matching the pattern.
        """
        try:
            if root:
                # If we have a root, search its descendants
                elements = root.descendants(class_name_re=pattern)
            else:
                # Otherwise, search all top-level windows and their descendants
                elements = []
                for window in findwindows.find_elements():  # type: ignore
                    try:
                        app = Application(backend="uia").connect(handle=window.handle)
                        win = app.window(handle=window.handle)
                        elements.extend(win.descendants(class_name_re=pattern))
                    except:
                        pass
            return elements
        except Exception:
            return []

    def _find_by_automation_id(self, root: Any, automation_id: str) -> List[Any]:
        """Find elements by automation ID.

        Args:
            root: The root element to start the search from, or None to use desktop.
            automation_id: The automation ID to search for.

        Returns:
            A list of elements with the given automation ID.
        """
        try:
            if root:
                # If we have a root, search its descendants
                elements = root.descendants(automation_id=automation_id)
            else:
                # Otherwise, search all top-level windows and their descendants
                elements = []
                for window in findwindows.find_elements():  # type: ignore
                    try:
                        app = Application(backend="uia").connect(handle=window.handle)
                        win = app.window(handle=window.handle)
                        elements.extend(win.descendants(automation_id=automation_id))
                    except:
                        pass
            return elements
        except Exception:
            return []

    def _find_by_control_type(self, root: Any, control_type: str) -> List[Any]:
        """Find elements by control type.

        Args:
            root: The root element to start the search from, or None to use desktop.
            control_type: The control type to search for.

        Returns:
            A list of elements with the given control type.
        """
        # Map string control type to pywinauto control type
        # Note: pywinauto uses different approach for control types
        # This is a simplified implementation
        try:
            if root:
                # If we have a root, search its descendants
                elements = root.descendants()
            else:
                # Otherwise, search all top-level windows and their descendants
                elements = []
                for window in findwindows.find_elements():  # type: ignore
                    try:
                        app = Application(backend="uia").connect(handle=window.handle)
                        win = app.window(handle=window.handle)
                        elements.extend(win.descendants())
                    except:
                        pass

            # Filter by control type
            result = []
            for elem in elements:
                try:
                    elem_type = elem.element_info.control_type
                    if elem_type and control_type.lower() in elem_type.lower():
                        result.append(elem)
                except:
                    pass
            return result
        except Exception:
            return []
