# -*- coding: utf-8 -*-
"""Keyboard-related keywords for PywinautoLibrary."""

import uiautomation as auto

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
        auto.SendKeys(text, delay=delay)
        self.info(f"Typed text '{text}' with delay {delay} seconds")

    @keyword
    def press_key(self, key: str) -> None:
        """Press a single key.

        Args:
            key: The key to press. See uiautomation documentation for supported keys.
        """
        auto.SendKeys(f"{{{key}}}")
        self.info(f"Pressed key '{key}'")

    @keyword
    def press_keys(self, *keys: str) -> None:
        """Press multiple keys in sequence.

        Args:
            *keys: The keys to press in sequence.
        """
        for key in keys:
            auto.SendKeys(f"{{{key}}}")
        self.info(f"Pressed keys {' '.join(keys)}")

    @keyword
    def press_modifier_and_key(self, modifier: str, key: str) -> None:
        """Press a modifier key and another key together.

        Args:
            modifier: The modifier key (Ctrl, Shift, Alt, Win).
            key: The key to press with the modifier.
        """
        modifier_map = {
            "ctrl": "Ctrl",
            "shift": "Shift",
            "alt": "Alt",
            "win": "Win",
            "command": "Win",  # For consistency with other libraries
            "option": "Alt",    # For consistency with other libraries
        }
        modifier_key = modifier_map.get(modifier.lower(), modifier)
        auto.SendKeys(f"{{{modifier_key}}}{key}{{{modifier_key}}}")
        self.info(f"Pressed {modifier}+{key}")

    @keyword
    def press_modifier_and_keys(self, modifier: str, *keys: str) -> None:
        """Press a modifier key and multiple keys in sequence.

        Args:
            modifier: The modifier key (Ctrl, Shift, Alt, Win).
            *keys: The keys to press in sequence with the modifier.
        """
        modifier_map = {
            "ctrl": "Ctrl",
            "shift": "Shift",
            "alt": "Alt",
            "win": "Win",
            "command": "Win",  # For consistency with other libraries
            "option": "Alt",    # For consistency with other libraries
        }
        modifier_key = modifier_map.get(modifier.lower(), modifier)
        for key in keys:
            auto.SendKeys(f"{{{modifier_key}}}{key}{{{modifier_key}}}")
        self.info(f"Pressed {modifier}+{', '.join(keys)}")

    @keyword
    def press_keys_together(self, *keys: str) -> None:
        """Press multiple keys together.

        Args:
            *keys: The keys to press together.
        """
        # Build the key string in the format {Key1}{Key2}...text{Key2}{Key1}
        key_string = "".join([f"{{{key}}}" for key in keys])
        auto.SendKeys(key_string)
        self.info(f"Pressed keys together: {'+'.join(keys)}")

    @keyword
    def input_special_keys(self, keys: str) -> None:
        """Input special keys using uiautomation syntax.

        Args:
            keys: The special keys to input. See uiautomation documentation for syntax.
        """
        auto.SendKeys(keys)
        self.info(f"Input special keys '{keys}'")
