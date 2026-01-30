# -*- coding: utf-8 -*-
"""
工具函数模块
包含辅助函数
"""


def deprecated_helper() -> str:
    """
    废弃的辅助函数
    请使用 modern_helper() 替代
    
    Returns:
        辅助处理结果
    """
    return "[DEPRECATED] Helper executed"


def modern_helper() -> str:
    """
    现代化的辅助函数
    推荐使用此方法
    
    Returns:
        辅助处理结果
    """
    return "[MODERN] Helper executed"


def format_output(data: str) -> str:
    """
    格式化输出
    
    Args:
        data: 输入数据
        
    Returns:
        格式化后的字符串
    """
    return f"=== {data} ==="
