import pytest
from unittest.mock import Mock
from PywinautoLibrary.base.librarycomponent import LibraryComponent

class TestTimeout:
    """测试超时处理功能"""
    
    def setup_method(self):
        """设置测试环境"""
        self.library_mock = Mock()
        self.library_mock.timeout = 10.0
        self.component = LibraryComponent(self.library_mock)
    
    def test_default_timeout(self):
        """测试默认超时设置"""
        assert self.component._get_timeout() == 10.0
    
    def test_float_timeout(self):
        """测试浮点数超时"""
        assert self.component._get_timeout(5.5) == 5.5
    
    def test_string_timeout_seconds(self):
        """测试字符串格式的秒超时"""
        assert self.component._get_timeout('5') == 5.0
        assert self.component._get_timeout('5s') == 5.0
        assert self.component._get_timeout('5.5s') == 5.5
    
    def test_string_timeout_milliseconds(self):
        """测试字符串格式的毫秒超时"""
        assert self.component._get_timeout('500ms') == 0.5
        assert self.component._get_timeout('1000ms') == 1.0
    
    def test_string_timeout_minutes(self):
        """测试字符串格式的分钟超时"""
        assert self.component._get_timeout('1m') == 60.0
        assert self.component._get_timeout('0.5m') == 30.0
    
    def test_string_timeout_hours(self):
        """测试字符串格式的小时超时"""
        assert self.component._get_timeout('1h') == 3600.0
        assert self.component._get_timeout('0.5h') == 1800.0
    
    def test_empty_string_timeout(self):
        """测试空字符串超时"""
        with pytest.raises(ValueError):
            self.component._get_timeout('')
    
    def test_invalid_string_timeout(self):
        """测试无效字符串超时"""
        with pytest.raises(ValueError):
            self.component._get_timeout('invalid')
