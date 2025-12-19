from unittest.mock import Mock, patch

import pytest

from PywinautoLibrary.errors import WindowNotFound
from PywinautoLibrary.keywords.window import WindowKeywords


class TestWindowKeywords:
    """测试窗口相关关键词"""

    def setup_method(self):
        """设置测试环境"""
        self.library_mock = Mock()
        self.library_mock.current_window = None
        self.window_keywords = WindowKeywords(self.library_mock)

    @patch("PywinautoLibrary.keywords.window.WindowKeywords.find_element")
    def test_open_window(self, mock_find_element):
        """测试打开窗口"""
        # 模拟找到窗口
        mock_window = Mock()
        mock_window.window_text.return_value = "Test Window"
        mock_find_element.return_value = mock_window

        # 执行测试
        self.window_keywords.open_window("test_window")

        # 验证结果
        mock_find_element.assert_called_once_with("test_window", root=None)
        mock_window.set_focus.assert_called_once()
        assert self.library_mock.current_window == mock_window

    @patch("PywinautoLibrary.keywords.window.WindowKeywords.find_element")
    def test_open_window_not_found(self, mock_find_element):
        """测试打开不存在的窗口"""
        # 模拟找不到窗口
        from PywinautoLibrary.errors import ElementNotFound

        mock_find_element.side_effect = ElementNotFound("Element not found")

        # 执行测试并验证结果
        with pytest.raises(WindowNotFound):
            self.window_keywords.open_window("non_existent_window")

    def test_close_window_current(self):
        """测试关闭当前窗口"""
        # 设置当前窗口
        mock_window = Mock()
        self.library_mock.current_window = mock_window

        # 执行测试
        self.window_keywords.close_window()

        # 验证结果
        mock_window.close.assert_called_once()
        assert self.library_mock.current_window is None

    def test_close_window_with_locator(self):
        """测试通过定位器关闭窗口"""
        # 模拟找到窗口
        mock_window = Mock()
        with patch.object(self.window_keywords, "find_element", return_value=mock_window):
            # 执行测试
            self.window_keywords.close_window("test_window")

            # 验证结果
            mock_window.close.assert_called_once()

    def test_close_window_no_current_window(self):
        """测试没有当前窗口时关闭窗口"""
        # 确保当前窗口为 None
        self.library_mock.current_window = None

        # 执行测试并验证结果
        with pytest.raises(WindowNotFound):
            self.window_keywords.close_window()

    @patch("PywinautoLibrary.keywords.window.WindowKeywords.find_element")
    def test_activate_window(self, mock_find_element):
        """测试激活窗口"""
        # 模拟找到窗口
        mock_window = Mock()
        mock_find_element.return_value = mock_window

        # 执行测试
        self.window_keywords.activate_window("test_window")

        # 验证结果
        mock_find_element.assert_called_once_with("test_window")
        mock_window.set_focus.assert_called_once()
        assert self.library_mock.current_window == mock_window

    @patch("PywinautoLibrary.keywords.window.WindowKeywords.find_element")
    def test_window_should_be_open(self, mock_find_element):
        """测试验证窗口是否打开"""
        # 模拟找到窗口
        mock_window = Mock()
        mock_find_element.return_value = mock_window

        # 执行测试（不应该抛出异常）
        self.window_keywords.window_should_be_open("test_window")

        # 验证结果
        mock_find_element.assert_called_once_with("test_window")

    @patch("PywinautoLibrary.keywords.window.WindowKeywords.find_element")
    def test_window_should_be_closed(self, mock_find_element):
        """测试验证窗口是否关闭"""
        # 模拟找不到窗口
        from PywinautoLibrary.errors import ElementNotFound

        mock_find_element.side_effect = ElementNotFound("Element not found")

        # 执行测试（不应该抛出异常）
        self.window_keywords.window_should_be_closed("test_window")

        # 验证结果
        mock_find_element.assert_called_once_with("test_window")

    def test_get_window_title_current(self):
        """测试获取当前窗口标题"""
        # 设置当前窗口
        mock_window = Mock()
        mock_window.window_text.return_value = "Test Window"
        self.library_mock.current_window = mock_window

        # 执行测试
        result = self.window_keywords.get_window_title()

        # 验证结果
        assert result == "Test Window"
        mock_window.window_text.assert_called_once()

    @patch("PywinautoLibrary.keywords.window.WindowKeywords.find_element")
    def test_get_window_title_with_locator(self, mock_find_element):
        """测试通过定位器获取窗口标题"""
        # 模拟找到窗口
        mock_window = Mock()
        mock_window.window_text.return_value = "Test Window"
        mock_find_element.return_value = mock_window

        # 执行测试
        result = self.window_keywords.get_window_title("test_window")

        # 验证结果
        assert result == "Test Window"
        mock_find_element.assert_called_once_with("test_window")
        mock_window.window_text.assert_called_once()
