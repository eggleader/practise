#!/usr/bin/env python3
"""
示例Python脚本
功能：演示基本的Git工作流程
作者：您的名字
日期：2024-01-20
"""

def add_numbers(a, b):
    """
    计算两个数字的和
    
    参数:
    a (int/float): 第一个数字
    b (int/float): 第二个数字
    
    返回:
    int/float: 两个数字的和
    """
    return a + b

def multiply_numbers(a, b):
    """
    计算两个数字的乘积
    
    参数:
    a (int/float): 第一个数字
    b (int/float): 第二个数字
    
    返回:
    int/float: 两个数字的乘积
    """
    return a * b

def main():
    """
    主函数 - 演示功能使用
    """
    print("Git工作流程演示程序")
    print("=" * 30)
    
    # 测试加法函数
    num1 = 10
    num2 = 5
    result_add = add_numbers(num1, num2)
    print(f"{num1} + {num2} = {result_add}")
    
    # 测试乘法函数
    result_multiply = multiply_numbers(num1, num2)
    print(f"{num1} × {num2} = {result_multiply}")
    
    print("程序执行完毕！")

# 标准的主程序检查
if __name__ == "__main__":
    main()
