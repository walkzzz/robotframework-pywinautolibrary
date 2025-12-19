from ..base import LibraryComponent as LibraryComponent
from robotlibcore import keyword

class KeyboardKeywords(LibraryComponent):
    """Keywords for controlling the keyboard."""
    def __init__(self, library) -> None:
        """Initialize KeyboardKeywords.

        Args:
            library: The main library instance.
        """
    @keyword
    def type_text(self, text: str, delay: float = 0.01) -> None:
        """Type text using the keyboard.

        Args:
            text: The text to type.
            delay: The delay between keystrokes in seconds.
        """
    @keyword
    def press_key(self, key: str) -> None:
        """Press a single key.

        Args:
            key: The key to press. See uiautomation documentation for supported keys.
        """
    @keyword
    def press_keys(self, *keys: str) -> None:
        """Press multiple keys in sequence.

        Args:
            *keys: The keys to press in sequence.
        """
    @keyword
    def press_modifier_and_key(self, modifier: str, key: str) -> None:
        """Press a modifier key and another key together.

        Args:
            modifier: The modifier key (Ctrl, Shift, Alt, Win).
            key: The key to press with the modifier.
        """
    @keyword
    def press_modifier_and_keys(self, modifier: str, *keys: str) -> None:
        """Press a modifier key and multiple keys in sequence.

        Args:
            modifier: The modifier key (Ctrl, Shift, Alt, Win).
            *keys: The keys to press in sequence with the modifier.
        """
    @keyword
    def press_keys_together(self, *keys: str) -> None:
        """Press multiple keys together.

        Args:
            *keys: The keys to press together.
        """
    @keyword
    def input_special_keys(self, keys: str) -> None:
        """Input special keys using uiautomation syntax.

        Args:
            keys: The special keys to input. See uiautomation documentation for syntax.
        """
