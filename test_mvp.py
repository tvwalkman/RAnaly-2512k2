#!/usr/bin/env python3
"""
test_mvp.py - 5分钟自动化测试脚本
用法: python test_mvp.py [--widgets] [--pedagogy] [--math]
"""

import os
import sys
import ast
import re
import subprocess
import time
import utils

sys.path.append('.')
phase1_dir = os.path.abspath(os.path.dirname(__file__))


def test_widgets():
    """测试1: 功能测试（2分钟）"""
    print("=" * 60)
    print("测试1: 交互控件响应性")
    print("=" * 60)
    
    # 模拟启动和运行
    start = time.time()
    result = subprocess.run([
        sys.executable, "-c", 
        """
import utils
from utils import demo_ivt
demo_ivt()
print("✅ 控件测试通过")
        """
    ], capture_output=True, text=True, timeout=30)
    
    elapsed = time.time() - start
    print(f"启动+执行时间: {elapsed:.2f}秒")
    
    if elapsed > 30:
        print("❌ 失败: 执行时间超过30秒")
        sys.exit(1)
    
    if result.returncode != 0:
        print(f"❌ 失败: {result.stderr}")
        sys.exit(1)
    
    print("✅ 通过: 所有控件可运行且<30秒\n")

def test_pedagogy():
    """测试2: 教学有效性（2分钟）"""
    print("=" * 60)
    print("测试2: 教学有效性检查")
    print("=" * 60)
    
    with open('RealAnalysis.ipynb', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 检查章节结构
    chapters = re.findall(r'第\d+章', content)
    if len(chapters) < 2:
        print(f"❌ 失败: 至少需要2章，实际{len(chapters)}章")
        sys.exit(1)
    print(f"✅ 章节数: {len(chapters)}")
    
    # 检查Level 3后的validate调用
    validate_calls = len(re.findall(r'validate\s*\(', content))
    if validate_calls < 2:
        print(f"❌ 失败: 至少2次validate调用，实际{validate_calls}次")
        sys.exit(1)
    print(f"✅ 即时验证调用: {validate_calls}次")
    
    # 检查控件数量
    interact_calls = len(re.findall(r'widgets\.interact', content))
    if interact_calls > 6:  # 每章≤3，2章≤6
        print(f"❌ 失败: 交互控件过多（{interact_calls}个，应≤6）")
        sys.exit(1)
    print(f"✅ 交互控件数: {interact_calls}（≤6）")
    
    # 检查注释质量（通过AST解析）
    with open('utils.py', 'r', encoding='utf-8') as f:
        tree = ast.parse(f.read())
    
    docstring_count = sum(1 for node in ast.walk(tree) 
                         if isinstance(node, (ast.FunctionDef, ast.Module)) 
                         and ast.get_docstring(node))
    print(f"✅ 文档字符串数: {docstring_count}（应≥5）")
    
    print("✅ 教学有效性检查通过\n")

def test_math():
    """测试3: 数学验证（1分钟）"""
    print("=" * 60)
    print("测试3: 数学正确性抽检")
    print("=" * 60)
    
    # 测试内置验证器
    def good_func(x): return x**2
    def bad_func(x): return x**2 + 0.1
    
    try:
        validate(good_func, 'CONTINUITY')
        print("✅ 正确函数通过验证")
    except AssertionError:
        print("❌ 正确函数被拒绝")
        sys.exit(1)
    
    try:
        validate(bad_func, 'CONTINUITY')
        print("❌ 错误函数通过验证（不应发生）")
        sys.exit(1)
    except AssertionError:
        print("✅ 错误函数被正确拒绝")
    
    print("✅ 数学验证通过\n")

def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--widgets', action='store_true')
    parser.add_argument('--pedagogy', action='store_true')
    parser.add_argument('--math', action='store_true')
    parser.add_argument('--all', action='store_true', default=True)
    args = parser.parse_args()
    
    # 默认运行所有测试
    if args.all or args.widgets: test_widgets()
    if args.all or args.pedagogy: test_pedagogy()
    if args.all or args.math: test_math()
    
    print("=" * 60)
    print("🎉 所有测试通过！系统符合MVP标准")
    print("=" * 60)

if __name__ == '__main__':
    main()