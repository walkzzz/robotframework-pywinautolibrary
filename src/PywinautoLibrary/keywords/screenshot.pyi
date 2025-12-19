from ..base import LibraryComponent as LibraryComponent
from ..errors import ElementNotFound as ElementNotFound
from ..locators.elementfinder import ElementFinder as ElementFinder
from _typeshed import Incomplete
from pywinauto.controls import uiawrapper as uiawrapper
from robotlibcore import keyword

class ScreenshotKeywords(LibraryComponent):
    """Keywords for taking screenshots."""
    element_finder: Incomplete
    def __init__(self, library) -> None:
        """Initialize ScreenshotKeywords.

        Args:
            library: The main library instance.
        """
    @keyword
    def capture_page_screenshot(self, filename: str | None = None) -> str:
        """### Capture Page Screenshot
        **Source:** PywinautoLibrary test library
        **Arguments:** `filename=None`
        
        **Description:**
        Capture a screenshot of the current window and save it to a file.
        - `filename`: The filename to save the screenshot as. If None, a timestamped filename will be used. The file will be saved as PNG format.
        
        **Example:**
        ```robot
        # 使用默认参数
        Capture Page Screenshot
        # 部分指定参数（指定文件名）
        Capture Page Screenshot    filename=window_screenshot.png
        # 另一个示例，使用带有路径的文件名
        Capture Page Screenshot    filename=output/screenshot_20230101.png
        ```
        """
    @keyword
    def capture_element_screenshot(self, locator: str, filename: str | None = None) -> str:
        """### Capture Element Screenshot
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`, `filename=None`
        
        **Description:**
        Capture a screenshot of a specific element and save it to a file.
        - `locator`: The locator of the element to capture. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        - `filename`: The filename to save the screenshot as. If None, a timestamped filename will be used. The file will be saved as PNG format.
        
        **Example:**
        ```robot
        # 使用默认参数（只指定元素）
        Capture Element Screenshot    name:Button
        # 部分指定参数（指定元素和文件名）
        Capture Element Screenshot    automation_id:Logo    filename=logo_screenshot.png
        # 全部指定参数，使用正则表达式定位器
        Capture Element Screenshot    name_re:.*Header.*    filename=header_element.png
        ```
        """
    @keyword
    def capture_screenshot(self, filename: str | None = None) -> str:
        """### Capture Screenshot
        **Source:** PywinautoLibrary test library
        **Arguments:** `filename=None`
        
        **Description:**
        Capture a screenshot of the entire screen and save it to a file.
        - `filename`: The filename to save the screenshot as. If None, a timestamped filename will be used. The file will be saved as PNG format.
        
        **Example:**
        ```robot
        # 使用默认参数
        Capture Screenshot
        # 部分指定参数（指定文件名）
        Capture Screenshot    filename=fullscreen_screenshot.png
        # 另一个示例，使用带有路径的文件名
        Capture Screenshot    filename=output/fullscreen_20230101.png
        ```
        """
