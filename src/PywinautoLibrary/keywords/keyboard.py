# -*- coding: utf-8 -*-
"""Keyboard-related keywords for PywinautoLibrary."""

from pywinauto import keyboard
from robotlibcore import keyword

from ..base import LibraryComponent


class KeyboardKeywords(LibraryComponent):
    """Keywords for controlling the keyboard."""

    def __init__(self, library):
        """Initialize KeyboardKeywords.

        Args:
            library: The main library instance.
        """
        LibraryComponent.__init__(self, library)

    @keyword
    def type_text(self, text: str, delay: float = 0.01) -> None:
        """Type text using the keyboard.

        Args:
            text: The text to type.
            delay: The delay between keystrokes in seconds.
        """
        keyboard.send_keys(text, pause=delay)
        self.info(f"Typed text '{text}' with delay {delay} seconds")

    @keyword
    def press_key(self, key: str) -> None:
        """Press a single key.

        Args:
            key: The key to press. See pywinauto documentation for supported keys.
        """
        keyboard.send_keys(f"{{{key}}}")
        self.info(f"Pressed key '{key}'")

    @keyword
    def press_keys(self, *keys: str) -> None:
        """Press multiple keys in sequence.

        Args:
            *keys: The keys to press in sequence.
        """
        for key in keys:
            keyboard.send_keys(f"{{{key}}}")
        self.info(f"Pressed keys {' '.join(keys)}")

    @keyword
    def press_modifier_and_key(self, modifier: str, key: str) -> None:
        """Press a modifier key and another key together.

        Args:
            modifier: The modifier key (Ctrl, Shift, Alt, Win).
            key: The key to press with the modifier.
        """
        modifier_map = {
            "ctrl": "^",
            "shift": "+",
            "alt": "%",
            "win": "{VK_LWIN}",
            "command": "{VK_LWIN}",  # For consistency with other libraries
            "option": "%",  # For consistency with other libraries
        }
        modifier_key = modifier_map.get(modifier.lower(), modifier)
        keyboard.send_keys(f"{modifier_key}{key}")
        self.info(f"Pressed {modifier}+{key}")

    @keyword
    def press_modifier_and_keys(self, modifier: str, *keys: str) -> None:
        """Press a modifier key and multiple keys in sequence.

        Args:
            modifier: The modifier key (Ctrl, Shift, Alt, Win).
            *keys: The keys to press in sequence with the modifier.
        """
        modifier_map = {
            "ctrl": "^",
            "shift": "+",
            "alt": "%",
            "win": "{VK_LWIN}",
            "command": "{VK_LWIN}",  # For consistency with other libraries
            "option": "%",  # For consistency with other libraries
        }
        modifier_key = modifier_map.get(modifier.lower(), modifier)
        for key in keys:
            keyboard.send_keys(f"{modifier_key}{key}")
        self.info(f"Pressed {modifier}+{', '.join(keys)}")

    @keyword
    def press_keys_together(self, *keys: str) -> None:
        """Press multiple keys together.

        Args:
            *keys: The keys to press together.
        """
        # Build the key string in pywinauto format
        key_map = {
            "ctrl": "^",
            "shift": "+",
            "alt": "%",
            "win": "{VK_LWIN}",
        }
        key_string = ""
        for key in keys:
            mapped_key = key_map.get(key.lower(), f"{{{key}}}")
            key_string += mapped_key
        keyboard.send_keys(key_string)
        self.info(f"Pressed keys together: {'+'.join(keys)}")

    @keyword
    def input_special_keys(self, keys: str) -> None:
        """Input special keys using pywinauto syntax.

        Args:
            keys: The special keys to input. See pywinauto documentation for syntax.
        """
        keyboard.send_keys(keys)
        self.info(f"Input special keys '{keys}'")
