from unittest.mock import Mock, patch

import pytest

from PywinautoLibrary.errors import ElementNotEnabled, ElementNotFound
from PywinautoLibrary.keywords.control import ControlKeywords


class TestControlKeywords:
    """测试控件相关关键词"""

    def setup_method(self):
        """设置测试环境"""
        self.library_mock = Mock()
        self.library_mock.current_window = Mock()
        self.control_keywords = ControlKeywords(self.library_mock)

    def test_click_element(self):
        """测试点击元素"""
        # 模拟找到元素
        mock_element = Mock()
        mock_element.is_enabled.return_value = True

        # 执行测试
        with patch.object(self.control_keywords, "find_element", return_value=mock_element):
            self.control_keywords.click_element("test_element")

            # 验证结果
            mock_element.is_enabled.assert_called_once()
            mock_element.click.assert_called_once()

    def test_click_element_not_enabled(self):
        """测试点击不可用元素"""
        # 模拟找到不可用元素
        mock_element = Mock()
        mock_element.is_enabled.return_value = False

        # 执行测试并验证结果
        with patch.object(self.control_keywords, "find_element", return_value=mock_element):
            with pytest.raises(ElementNotEnabled):
                self.control_keywords.click_element("test_element")

    def test_double_click_element(self):
        """测试双击元素"""
        # 模拟找到元素
        mock_element = Mock()
        mock_element.is_enabled.return_value = True

        # 执行测试
        with patch.object(self.control_keywords, "find_element", return_value=mock_element):
            self.control_keywords.double_click_element("test_element")

            # 验证结果
            mock_element.is_enabled.assert_called_once()
            mock_element.double_click.assert_called_once()

    def test_right_click_element(self):
        """测试右键点击元素"""
        # 模拟找到元素
        mock_element = Mock()

        # 执行测试
        with patch.object(self.control_keywords, "find_element", return_value=mock_element):
            self.control_keywords.right_click_element("test_element")

            # 验证结果
            mock_element.right_click.assert_called_once()

    def test_input_text(self):
        """测试输入文本"""
        # 模拟找到元素
        mock_element = Mock()
        mock_element.is_enabled.return_value = True

        # 执行测试
        with patch.object(self.control_keywords, "find_element", return_value=mock_element):
            with patch.object(self.control_keywords, "_clear_control_text"):
                with patch.object(self.control_keywords, "_set_control_text"):
                    self.control_keywords.input_text("test_element", "test text")

                    # 验证结果
                    mock_element.is_enabled.assert_called_once()
                    self.control_keywords._clear_control_text.assert_called_once_with(mock_element)
                    self.control_keywords._set_control_text.assert_called_once_with(mock_element, "test text")

    def test_clear_text(self):
        """测试清除文本"""
        # 模拟找到元素
        mock_element = Mock()
        mock_element.is_enabled.return_value = True

        # 执行测试
        with patch.object(self.control_keywords, "find_element", return_value=mock_element):
            with patch.object(self.control_keywords, "_clear_control_text"):
                self.control_keywords.clear_text("test_element")

                # 验证结果
                mock_element.is_enabled.assert_called_once()
                self.control_keywords._clear_control_text.assert_called_once_with(mock_element)

    def test_get_text(self):
        """测试获取文本"""
        # 模拟找到元素并返回文本
        mock_element = Mock()
        mock_element.window_text.return_value = "test text"

        # 执行测试
        with patch.object(self.control_keywords, "find_element", return_value=mock_element):
            result = self.control_keywords.get_text("test_element")

            # 验证结果
            assert result == "test text"
            mock_element.window_text.assert_called_once()

    def test_element_should_exist(self):
        """测试元素应该存在"""
        # 模拟找到元素
        mock_element = Mock()

        # 执行测试（不应该抛出异常）
        with patch.object(self.control_keywords, "find_element", return_value=mock_element):
            self.control_keywords.element_should_exist("test_element")

    def test_element_should_exist_not_found(self):
        """测试元素应该存在但未找到"""
        # 模拟找不到元素
        with patch.object(self.control_keywords, "find_element", side_effect=ElementNotFound("Element not found")):
            with pytest.raises(ElementNotFound):
                self.control_keywords.element_should_exist("test_element")

    def test_element_should_not_exist(self):
        """测试元素应该不存在"""
        # 模拟找不到元素
        with patch.object(self.control_keywords, "find_element", side_effect=ElementNotFound("Element not found")):
            self.control_keywords.element_should_not_exist("test_element")

    def test_element_should_not_exist_found(self):
        """测试元素应该不存在但找到了"""
        # 模拟找到元素
        mock_element = Mock()

        with patch.object(self.control_keywords, "find_element", return_value=mock_element):
            with pytest.raises(AssertionError):
                self.control_keywords.element_should_not_exist("test_element")

    def test_element_should_be_visible(self):
        """测试元素应该可见"""
        # 模拟找到可见元素
        mock_element = Mock()
        mock_element.is_visible.return_value = True

        with patch.object(self.control_keywords, "find_element", return_value=mock_element):
            self.control_keywords.element_should_be_visible("test_element")
            mock_element.is_visible.assert_called_once()

    def test_element_should_be_enabled(self):
        """测试元素应该可用"""
        # 模拟找到可用元素
        mock_element = Mock()
        mock_element.is_enabled.return_value = True

        with patch.object(self.control_keywords, "find_element", return_value=mock_element):
            self.control_keywords.element_should_be_enabled("test_element")
            mock_element.is_enabled.assert_called_once()

    def test_select_checkbox(self):
        """测试选择复选框"""
        # 模拟找到未选中的复选框
        mock_element = Mock()
        mock_element.is_enabled.return_value = True
        mock_element.get_toggle_state.return_value = False

        with patch.object(self.control_keywords, "find_element", return_value=mock_element):
            self.control_keywords.select_checkbox("test_checkbox")

            mock_element.is_enabled.assert_called_once()
            mock_element.get_toggle_state.assert_called_once()
            mock_element.click.assert_called_once()

    def test_select_checkbox_already_selected(self):
        """测试选择已选中的复选框"""
        # 模拟找到已选中的复选框
        mock_element = Mock()
        mock_element.is_enabled.return_value = True
        mock_element.get_toggle_state.return_value = True

        with patch.object(self.control_keywords, "find_element", return_value=mock_element):
            self.control_keywords.select_checkbox("test_checkbox")

            mock_element.is_enabled.assert_called_once()
            mock_element.get_toggle_state.assert_called_once()
            mock_element.click.assert_not_called()
