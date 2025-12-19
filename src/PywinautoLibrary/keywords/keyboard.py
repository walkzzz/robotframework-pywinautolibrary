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
        """### Type Text
        **Source:** PywinautoLibrary test library
        **Arguments:** `text`, `delay=0.01`
        
        **Description:**
        Type text using the keyboard with configurable delay between keystrokes.
        - `text`: The text to type using the keyboard.
        - `delay`: The delay between keystrokes in seconds. Default is 0.01 seconds.
        
        **Example:**
        ```robot
        # 使用默认参数
        Type Text    Hello, Robot Framework!
        # 部分指定参数
        Type Text    Hello, Robot Framework!    delay=0.05
        # 另一个示例，使用特殊字符
        Type Text    This is a test with numbers 123 and symbols !@#    delay=0.1
        ```
        """
        keyboard.send_keys(text, pause=delay)
        self.info(f"Typed text '{text}' with delay {delay} seconds")

    @keyword
    def press_key(self, key: str) -> None:
        """### Press Key
        **Source:** PywinautoLibrary test library
        **Arguments:** `key`
        
        **Description:**
        Press a single key on the keyboard.
        - `key`: The key to press. See pywinauto documentation for supported keys (e.g., ENTER, TAB, SPACE, BACKSPACE, ESC, etc.).
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Press Key    ENTER
        # 另一个示例，使用不同的按键
        Press Key    TAB
        # 使用特殊按键
        Press Key    SPACE
        ```
        """
        keyboard.send_keys(f"{{{key}}}")
        self.info(f"Pressed key '{key}'")

    @keyword
    def press_keys(self, *keys: str) -> None:
        """### Press Keys
        **Source:** PywinautoLibrary test library
        **Arguments:** `*keys`
        
        **Description:**
        Press multiple keys in sequence.
        - `*keys`: The keys to press in sequence. Each key should be specified as a separate argument.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Press Keys    CTRL    A    DEL
        # 另一个示例，使用不同的按键序列
        Press Keys    ALT    F    X
        # 使用功能键序列
        Press Keys    F1    F2    F3
        ```
        """
        for key in keys:
            keyboard.send_keys(f"{{{key}}}")
        self.info(f"Pressed keys {' '.join(keys)}")

    @keyword
    def press_modifier_and_key(self, modifier: str, key: str) -> None:
        """### Press Modifier And Key
        **Source:** PywinautoLibrary test library
        **Arguments:** `modifier`, `key`
        
        **Description:**
        Press a modifier key and another key together (e.g., Ctrl+C, Alt+F4).
        - `modifier`: The modifier key (Ctrl, Shift, Alt, Win).
        - `key`: The key to press with the modifier.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Press Modifier And Key    CTRL    C
        # 另一个示例，使用不同的修饰键
        Press Modifier And Key    SHIFT    A
        # 使用Alt修饰键
        Press Modifier And Key    ALT    F4
        ```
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
        """### Press Modifier And Keys
        **Source:** PywinautoLibrary test library
        **Arguments:** `modifier`, `*keys`
        
        **Description:**
        Press a modifier key and multiple keys in sequence (e.g., Ctrl+A, Ctrl+C, Ctrl+V).
        - `modifier`: The modifier key (Ctrl, Shift, Alt, Win).
        - `*keys`: The keys to press in sequence with the modifier. Each key should be specified as a separate argument.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Press Modifier And Keys    CTRL    A    C    V
        # 另一个示例，使用不同的修饰键
        Press Modifier And Keys    SHIFT    A    B    C
        # 使用Alt修饰键和功能键
        Press Modifier And Keys    ALT    F    O    S
        ```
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
        """### Press Keys Together
        **Source:** PywinautoLibrary test library
        **Arguments:** `*keys`
        
        **Description:**
        Press multiple keys together simultaneously (e.g., Ctrl+Shift+A).
        - `*keys`: The keys to press together. Each key should be specified as a separate argument.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Press Keys Together    CTRL    SHIFT    A
        # 另一个示例，使用不同的按键组合
        Press Keys Together    CTRL    ALT    DEL
        # 使用Win键组合
        Press Keys Together    WIN    E
        ```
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
        """### Input Special Keys
        **Source:** PywinautoLibrary test library
        **Arguments:** `keys`
        
        **Description:**
        Input special keys using pywinauto syntax for complex keyboard sequences.
        - `keys`: The special keys to input. See pywinauto documentation for supported syntax.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Input Special Keys    {CTRL}{A}{DELETE}
        # 另一个示例，使用更复杂的按键序列
        Input Special Keys    {ALT}{F}{X}
        # 使用特殊按键组合
        Input Special Keys    {WIN}{R}cmd.exe{ENTER}
        ```
        """
        keyboard.send_keys(keys)
        self.info(f"Input special keys '{keys}'")
