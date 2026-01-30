# -*- coding: utf-8 -*-
"""
主程序入口
演示废弃 API 的使用
"""

from utils import deprecated_helper


def old_api_call(data: str) -> str:
    """
    废弃的 API 调用
    请使用 new_api_call() 替代
    """
    return f"[OLD] Processing: {data}"


def new_api_call(data: str) -> str:
    """
    新版 API 调用
    推荐使用此方法
    """
    return f"[NEW] Processing: {data}"


def process_data(input_data: str) -> dict:
    """
    处理数据的主函数
    
    Args:
        input_data: 输入数据字符串
        
    Returns:
        处理结果字典
    """
    # TODO: 需要将 old_api_call 替换为 new_api_call
    result = old_api_call(input_data)
    helper_result = deprecated_helper()
    
    return {
        "status": "success",
        "result": result,
        "helper": helper_result,
    }


def main():
    """主函数"""
    print("=== 废弃 API 迁移演示 ===")
    
    test_data = "Hello, World!"
    output = process_data(test_data)
    
    print(f"处理结果: {output}")


if __name__ == "__main__":
    main()
