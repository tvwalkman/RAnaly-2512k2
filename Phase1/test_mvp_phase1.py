#!/usr/bin/env python3
"""
test_mvp_phase1.py - Phase 1自动化测试脚本
用法: python Phase1/test_mvp_phase1.py (--all | --widgets | --pedagogy | --math)
"""

import argparse
import os
import re
import subprocess
import sys
import time


PHASE_DIR = os.path.dirname(os.path.abspath(__file__))
NOTEBOOK_PATH = os.path.join(PHASE_DIR, "RealAnalysis_Phase1.ipynb")


def test_widgets() -> None:
    print("=" * 60)
    print("测试1: Phase 1核心功能与导入")
    print("=" * 60)

    start = time.time()
    result = subprocess.run(
        [
            sys.executable,
            "-c",
            """
import utils
from utils import check_environment, dedekind_cut, find_delta
check_environment()
assert isinstance(dedekind_cut(2.2360679), bool)
delta = find_delta(lambda x: x**2, x0=0.0, epsilon=0.1, max_iter=50)
assert delta is None or delta > 0
print("✅ Phase 1 核心功能抽检通过")
            """,
        ],
        capture_output=True,
        text=True,
        timeout=45,
        cwd=PHASE_DIR,
    )

    elapsed = time.time() - start
    print(f"启动+执行时间: {elapsed:.2f}秒")

    if result.returncode != 0:
        print(result.stdout)
        print(result.stderr)
        sys.exit(1)

    if elapsed > 45:
        print("❌ 失败: 执行时间超过45秒")
        sys.exit(1)

    print("✅ 通过: Phase 1 核心功能正常\n")


def test_pedagogy() -> None:
    print("=" * 60)
    print("测试2: Phase 1教学结构检查")
    print("=" * 60)

    if not os.path.exists(NOTEBOOK_PATH):
        print(f"❌ 失败: 未找到 {NOTEBOOK_PATH}")
        sys.exit(1)

    with open(NOTEBOOK_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    required_chapters = ["第1章", "第2章", "第3章", "第4章"]
    chapters_found = set(re.findall(r"第[1-4]章", content))
    for ch in required_chapters:
        if ch not in chapters_found:
            print(f"❌ 失败: 缺少{ch}")
            sys.exit(1)
    print("✅ 章节完整性: 1-4章全部存在")

    validate_calls = len(re.findall(r"validate\s*\(", content))
    if validate_calls < 2:
        print(f"❌ 失败: 验证调用不足（{validate_calls}次，应≥2）")
        sys.exit(1)
    print(f"✅ 即时验证调用: {validate_calls}次（≥2）")

    interact_calls = len(re.findall(r"widgets\.interact", content))
    if interact_calls > 12:
        print(f"❌ 失败: 交互控件过多（{interact_calls}个，应≤12）")
        sys.exit(1)
    print(f"✅ 交互控件数: {interact_calls}个（≤12）")

    print("✅ Phase 1教学结构检查通过\n")


def test_math() -> None:
    print("=" * 60)
    print("测试3: Phase 1数学验证抽检")
    print("=" * 60)

    sys.path.insert(0, PHASE_DIR)
    from utils import validate

    def student_dedekind_cut(x: float) -> bool:
        return x * x < 5

    try:
        root = validate(student_dedekind_cut, "DEDEKIND_CUT")
        if abs(root * root - 5) > 1e-3:
            print("❌ 失败: DEDEKIND_CUT 返回值不合理")
            sys.exit(1)
        print("✅ DEDEKIND_CUT 验证通过")
    except Exception as e:
        print(f"❌ 失败: DEDEKIND_CUT 验证异常: {e}")
        sys.exit(1)

    def good_continuity(x: float) -> float:
        if abs(x) < 1e-12:
            return 1.0
        return float(__import__("math").sin(x) / x)

    try:
        validate(good_continuity, "CONTINUITY")
        print("✅ CONTINUITY 验证通过")
    except Exception as e:
        print(f"❌ 失败: CONTINUITY 验证异常: {e}")
        sys.exit(1)

    print("\n✅ Phase 1数学验证通过\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Phase 1 MVP测试")
    parser.add_argument("--all", action="store_true", default=True)
    parser.add_argument("--widgets", action="store_true")
    parser.add_argument("--pedagogy", action="store_true")
    parser.add_argument("--math", action="store_true")
    args = parser.parse_args()

    if args.widgets or args.pedagogy or args.math:
        args.all = False

    if args.all or args.widgets:
        test_widgets()
    if args.all or args.pedagogy:
        test_pedagogy()
    if args.all or args.math:
        test_math()

    print("=" * 60)
    print("🎉 Phase 1所有测试通过！系统符合教学MVP标准")
    print("=" * 60)


if __name__ == "__main__":
    main()
