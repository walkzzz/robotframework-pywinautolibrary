# -*- coding: utf-8 -*-
"""Element finding functionality for PywinautoLibrary."""

from typing import Any, List, Optional, Union

import uiautomation as auto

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
            root: The root element to start the search from, or None to use the desktop.

        Returns:
            The found UI element.

        Raises:
            ElementNotFound: If no element is found matching the locator.
            InvalidLocator: If the locator format is invalid.
        """
        # If no root is provided, use the desktop root
        if root is None:
            root = auto.GetRootControl()

        strategy, locator_value = self._parse_locator(locator)
        
        try:
            # Try the specified strategy first
            elements = self.strategies[strategy](root, locator_value)
            if elements:
                return elements[0]
        except AttributeError as e:
            # Handle case where root doesn't have FindAll method
            # Logging is not available here, continue with fallback
            pass
        # Fallback to searching from desktop root
        desktop_root = auto.GetRootControl()
        elements = self.strategies[strategy](desktop_root, locator_value)
        
        if not elements:
            raise ElementNotFound(f"Element with locator '{locator}' not found.")

        # If we have multiple elements, try to find the one that is a descendant of the original root
        if root != desktop_root:
            for element in elements:
                if self._is_descendant(element, root):
                    return element
        
        # Otherwise, return the first element
        return elements[0]

    def find_elements(self, locator: str, root: Optional[Any] = None) -> List[Any]:
        """Find multiple UI elements based on the given locator.

        Args:
            locator: The locator string to use for finding elements.
            root: The root element to start the search from, or None to use the desktop.

        Returns:
            A list of found UI elements.

        Raises:
            InvalidLocator: If the locator format is invalid.
        """
        if root is None:
            root = auto.GetRootControl()

        strategy, locator_value = self._parse_locator(locator)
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
        """Find elements by name.

        Args:
            root: The root element to start the search from.
            name: The name to search for.

        Returns:
            A list of elements with the given name.
        """
        try:
            return root.FindAll(auto.Control, depth=-1, Name=name)
        except AttributeError:
            # If root doesn't have FindAll method, use root as context for finding elements
            # Fallback to finding from desktop root and filtering by top-level control
            elements = auto.GetRootControl().FindAll(auto.Control, depth=-1, Name=name)
            # Filter elements that are descendants of the original root
            return [elem for elem in elements if self._is_descendant(elem, root)]

    def _find_by_class_name(self, root: Any, class_name: str) -> List[Any]:
        """Find elements by class name.

        Args:
            root: The root element to start the search from.
            class_name: The class name to search for.

        Returns:
            A list of elements with the given class name.
        """
        try:
            return root.FindAll(auto.Control, depth=-1, ClassName=class_name)
        except AttributeError:
            # If root doesn't have FindAll method, filter elements from desktop root
            elements = auto.GetRootControl().FindAll(auto.Control, depth=-1, ClassName=class_name)
            return [elem for elem in elements if self._is_descendant(elem, root)]

    def _find_by_id(self, root: Any, id_value: str) -> List[Any]:
        """Find elements by ID.

        Args:
            root: The root element to start the search from.
            id_value: The ID to search for.

        Returns:
            A list of elements with the given ID.
        """
        try:
            return root.FindAll(auto.Control, depth=-1, AutomationId=id_value)
        except AttributeError:
            # If root doesn't have FindAll method, filter elements from desktop root
            elements = auto.GetRootControl().FindAll(auto.Control, depth=-1, AutomationId=id_value)
            return [elem for elem in elements if self._is_descendant(elem, root)]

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
        parent = element.GetParentControl()
        while parent:
            if parent == ancestor:
                return True
            parent = parent.GetParentControl()
        return False

    def _find_by_path(self, root: Any, path: str) -> List[Any]:
        """Find elements by full path.

        Args:
            root: The root element to start the search from.
            path: The full path to the element.

        Returns:
            A list containing the element at the given path, or an empty list if not found.
        """
        try:
            element = auto.ControlFromPath(path)
            # Check if the element is a descendant of the root
            if self._is_descendant(element, root):
                return [element]
            return []
        except LookupError:
            return []

    def _find_by_name_re(self, root: Any, pattern: str) -> List[Any]:
        """Find elements by name using regular expression.

        Args:
            root: The root element to start the search from.
            pattern: The regular expression pattern to match against element names.

        Returns:
            A list of elements with names matching the pattern.
        """
        try:
            return root.FindAll(auto.Control, depth=-1, NameRegEx=pattern)
        except AttributeError:
            # If root doesn't have FindAll method, filter elements from desktop root
            elements = auto.GetRootControl().FindAll(auto.Control, depth=-1, NameRegEx=pattern)
            return [elem for elem in elements if self._is_descendant(elem, root)]

    def _find_by_class_name_re(self, root: Any, pattern: str) -> List[Any]:
        """Find elements by class name using regular expression.

        Args:
            root: The root element to start the search from.
            pattern: The regular expression pattern to match against class names.

        Returns:
            A list of elements with class names matching the pattern.
        """
        try:
            return root.FindAll(auto.Control, depth=-1, ClassNameRegEx=pattern)
        except AttributeError:
            # If root doesn't have FindAll method, filter elements from desktop root
            elements = auto.GetRootControl().FindAll(auto.Control, depth=-1, ClassNameRegEx=pattern)
            return [elem for elem in elements if self._is_descendant(elem, root)]

    def _find_by_automation_id(self, root: Any, automation_id: str) -> List[Any]:
        """Find elements by automation ID.

        Args:
            root: The root element to start the search from.
            automation_id: The automation ID to search for.

        Returns:
            A list of elements with the given automation ID.
        """
        try:
            return root.FindAll(auto.Control, depth=-1, AutomationId=automation_id)
        except AttributeError:
            # If root doesn't have FindAll method, filter elements from desktop root
            elements = auto.GetRootControl().FindAll(auto.Control, depth=-1, AutomationId=automation_id)
            return [elem for elem in elements if self._is_descendant(elem, root)]

    def _find_by_control_type(self, root: Any, control_type: str) -> List[Any]:
        """Find elements by control type.

        Args:
            root: The root element to start the search from.
            control_type: The control type to search for.

        Returns:
            A list of elements with the given control type.
        """
        # Map string control type to uiautomation control type
        control_type_map = {
            "button": auto.ButtonControl,
            "edit": auto.EditControl,
            "combobox": auto.ComboBoxControl,
            "list": auto.ListControl,
            "listitem": auto.ListItemControl,
            "checkbox": auto.CheckBoxControl,
            "radiobutton": auto.RadioButtonControl,
            "menu": auto.MenuControl,
            "menuitem": auto.MenuItemControl,
            "tab": auto.TabControl,
            "tabitem": auto.TabItemControl,
            "window": auto.WindowControl,
            "dialog": auto.WindowControl,
            "text": auto.TextControl,
            "label": auto.TextControl,
            "image": auto.ImageControl,
            "toolbar": auto.ToolBarControl,
            "statusbar": auto.StatusBarControl,
            "scrollbar": auto.ScrollBarControl,
            "slider": auto.SliderControl,
            "progressbar": auto.ProgressBarControl,
            "calendar": auto.CalendarControl,
            "grid": auto.GridControl,
            "row": auto.RowControl,
            "cell": auto.CellControl,
        }

        control_class = control_type_map.get(control_type.lower())
        if not control_class:
            raise InvalidLocator(f"Invalid control type '{control_type}'.")

        try:
            return root.FindAll(control_class, depth=-1)
        except AttributeError:
            # If root doesn't have FindAll method, filter elements from desktop root
            elements = auto.GetRootControl().FindAll(control_class, depth=-1)
            return [elem for elem in elements if self._is_descendant(elem, root)]
