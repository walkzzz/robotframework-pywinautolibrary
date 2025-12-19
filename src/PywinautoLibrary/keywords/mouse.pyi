from ..base import LibraryComponent as LibraryComponent
from ..errors import ElementNotFound as ElementNotFound
from ..locators.elementfinder import ElementFinder as ElementFinder
from _typeshed import Incomplete
from robotlibcore import keyword

class MouseKeywords(LibraryComponent):
    """Keywords for controlling the mouse."""
    element_finder: Incomplete
    def __init__(self, library) -> None:
        """Initialize MouseKeywords.

        Args:
            library: The main library instance.
        """
    @keyword
    def click_mouse_at_coordinates(self, x: int, y: int, button: str = 'left') -> None:
        '''### Click Mouse At Coordinates
        **Source:** PywinautoLibrary test library
        **Arguments:** `x`, `y`, `button="left"`
        
        **Description:**
        Click the mouse at the specified screen coordinates.
        - `x`: The x-coordinate on the screen.
        - `y`: The y-coordinate on the screen.
        - `button`: The mouse button to click (left, right, middle). Default is "left".
        
        **Example:**
        ```robot
        # 使用默认参数
        Click Mouse At Coordinates    100    200
        # 部分指定参数
        Click Mouse At Coordinates    100    200    button=right
        # 全部指定参数，使用中间键
        Click Mouse At Coordinates    300    400    button=middle
        ```
        '''
    @keyword
    def double_click_mouse_at_coordinates(self, x: int, y: int, button: str = 'left') -> None:
        '''### Double Click Mouse At Coordinates
        **Source:** PywinautoLibrary test library
        **Arguments:** `x`, `y`, `button="left"`
        
        **Description:**
        Double-click the mouse at the specified screen coordinates.
        - `x`: The x-coordinate on the screen.
        - `y`: The y-coordinate on the screen.
        - `button`: The mouse button to double-click (left, right, middle). Default is "left".
        
        **Example:**
        ```robot
        # 使用默认参数
        Double Click Mouse At Coordinates    100    200
        # 部分指定参数
        Double Click Mouse At Coordinates    100    200    button=right
        # 全部指定参数，使用中间键
        Double Click Mouse At Coordinates    300    400    button=middle
        ```
        '''
    @keyword
    def right_click_mouse_at_coordinates(self, x: int, y: int) -> None:
        """### Right Click Mouse At Coordinates
        **Source:** PywinautoLibrary test library
        **Arguments:** `x`, `y`
        
        **Description:**
        Right-click the mouse at the specified screen coordinates.
        - `x`: The x-coordinate on the screen.
        - `y`: The y-coordinate on the screen.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Right Click Mouse At Coordinates    100    200
        # 另一个示例，使用不同的坐标
        Right Click Mouse At Coordinates    300    400
        # 使用窗口中的特定位置坐标
        Right Click Mouse At Coordinates    500    600
        ```
        """
    @keyword
    def move_mouse_to_coordinates(self, x: int, y: int) -> None:
        """### Move Mouse To Coordinates
        **Source:** PywinautoLibrary test library
        **Arguments:** `x`, `y`
        
        **Description:**
        Move the mouse cursor to the specified screen coordinates.
        - `x`: The x-coordinate on the screen.
        - `y`: The y-coordinate on the screen.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Move Mouse To Coordinates    100    200
        # 另一个示例，使用不同的坐标
        Move Mouse To Coordinates    300    400
        # 移动到窗口中的特定位置
        Move Mouse To Coordinates    500    600
        ```
        """
    @keyword
    def move_mouse_over_element(self, locator: str) -> None:
        """### Move Mouse Over Element
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`
        
        **Description:**
        Move the mouse cursor over the center of the specified element.
        - `locator`: The locator of the element to move the mouse over. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Move Mouse Over Element    name:Button
        # 另一个示例，使用不同的定位器格式
        Move Mouse Over Element    automation_id:Link
        # 使用正则表达式定位器
        Move Mouse Over Element    name_re:.*Menu.*
        ```
        """
    @keyword
    def drag_and_drop(self, source_locator: str, target_locator: str) -> None:
        """### Drag And Drop
        **Source:** PywinautoLibrary test library
        **Arguments:** `source_locator`, `target_locator`
        
        **Description:**
        Drag an element from its source location to a target location.
        - `source_locator`: The locator of the element to drag. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        - `target_locator`: The locator of the target location. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Drag And Drop    name:File1    name:Folder1
        # 另一个示例，使用不同的定位器格式
        Drag And Drop    automation_id:item1    automation_id:container
        # 使用正则表达式定位器
        Drag And Drop    name_re:.*Document.*    name_re:.*Archive.*
        ```
        """
    @keyword
    def drag_and_drop_by_offset(self, locator: str, x_offset: int, y_offset: int) -> None:
        """### Drag And Drop By Offset
        **Source:** PywinautoLibrary test library
        **Arguments:** `locator`, `x_offset`, `y_offset`
        
        **Description:**
        Drag an element by the specified offset in the x and y directions.
        - `locator`: The locator of the element to drag. Supported formats include name, class_name, id, automation_id, name_re, class_name_re, control_type.
        - `x_offset`: The offset in the x-direction (positive for right, negative for left).
        - `y_offset`: The offset in the y-direction (positive for down, negative for up).
        
        **Example:**
        ```robot
        # 使用默认参数（该关键字只有必填参数）
        Drag And Drop By Offset    name:Slider    100    0
        # 另一个示例，向下拖动
        Drag And Drop By Offset    automation_id:ScrollBar    0    50
        # 向左上方拖动
        Drag And Drop By Offset    name_re:.*Handle.*    -50    -30
        ```
        """
    @keyword
    def scroll_mouse_wheel(self, clicks: int, locator: str = None) -> None:
        """### Scroll Mouse Wheel
        **Source:** PywinautoLibrary test library
        **Arguments:** `clicks`, `locator=None`
        
        **Description:**
        Scroll the mouse wheel a specified number of clicks, either at the current mouse position or on a specific element.
        - `clicks`: The number of clicks to scroll (positive for up, negative for down).
        - `locator`: The locator of the element to scroll, or None to scroll at the current mouse position.
        
        **Example:**
        ```robot
        # 使用默认参数（只指定滚动次数）
        Scroll Mouse Wheel    5
        # 部分指定参数（指定元素和向上滚动）
        Scroll Mouse Wheel    5    locator=name:ScrollableArea
        # 全部指定参数，向下滚动
        Scroll Mouse Wheel    -3    locator=automation_id:contentPanel
        ```
        """
