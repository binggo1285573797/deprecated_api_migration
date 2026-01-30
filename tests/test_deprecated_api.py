# -*- coding: utf-8 -*-
"""
单元测试模块
测试废弃 API 和新 API 的功能
"""

import unittest
import sys
import os

# 添加父目录到路径以导入模块
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import old_api_call, new_api_call, process_data
from utils import deprecated_helper, modern_helper


class TestDeprecatedAPI(unittest.TestCase):
    """测试废弃 API"""
    
    def test_old_api_call(self):
        """测试旧 API 调用"""
        # TODO: 需要更新为测试 new_api_call
        result = old_api_call("test")
        self.assertIn("Processing", result)
    
    def test_deprecated_helper(self):
        """测试废弃的辅助函数"""
        # TODO: 需要更新为测试 modern_helper
        result = deprecated_helper()
        self.assertIsInstance(result, str)
    
    def test_process_data(self):
        """测试数据处理函数"""
        result = process_data("hello")
        self.assertEqual(result["status"], "success")
        self.assertIn("result", result)


class TestNewAPI(unittest.TestCase):
    """测试新 API"""
    
    def test_new_api_call(self):
        """测试新 API 调用"""
        result = new_api_call("test")
        self.assertIn("[NEW]", result)
    
    def test_modern_helper(self):
        """测试现代辅助函数"""
        result = modern_helper()
        self.assertIn("[MODERN]", result)


if __name__ == "__main__":
    unittest.main()
