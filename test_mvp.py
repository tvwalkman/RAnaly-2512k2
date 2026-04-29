#!/usr/bin/env python3
"""
test_mvp.py - 仓库级自动化验收脚本
用法: python test_mvp.py [--phase1] [--phase2] [--phase3] [--modeling]
"""

import os
import sys
import subprocess
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent


def _run(cmd: list[str], cwd: Path) -> None:
    proc = subprocess.run(
        cmd,
        cwd=str(cwd),
        text=True,
    )
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)


def run_phase1() -> None:
    print("=" * 60)
    print("Phase 1: 自动化验收")
    print("=" * 60)
    _run([sys.executable, "test_mvp_phase1.py", "--all"], ROOT_DIR / "Phase1")


def run_phase2() -> None:
    print("=" * 60)
    print("Phase 2: 自动化验收")
    print("=" * 60)
    _run([sys.executable, "test_mvp_phase2.py", "--all"], ROOT_DIR / "Phase2")


def run_phase3() -> None:
    print("=" * 60)
    print("Phase 3: 自动化验收")
    print("=" * 60)
    _run([sys.executable, "test_mvp_phase3.py", "--all"], ROOT_DIR / "Phase3")


def run_modeling() -> None:
    print("=" * 60)
    print("Modeling-33: 生成器自检（生成 Notebook）")
    print("=" * 60)
    _run([sys.executable, "generator.py"], ROOT_DIR / "Modeling-33")


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="仓库级自动化验收")
    parser.add_argument("--phase1", action="store_true")
    parser.add_argument("--phase2", action="store_true")
    parser.add_argument("--phase3", action="store_true")
    parser.add_argument("--modeling", action="store_true")
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()

    if not (args.all or args.phase1 or args.phase2 or args.phase3 or args.modeling):
        args.phase1 = True
        args.phase2 = True
        args.phase3 = True

    if args.all:
        args.phase1 = True
        args.phase2 = True
        args.phase3 = True
        args.modeling = True

    if args.phase1:
        run_phase1()
    if args.phase2:
        run_phase2()
    if args.phase3:
        run_phase3()
    if args.modeling:
        run_modeling()

    print("=" * 60)
    print("🎉 仓库级验收完成")
    print("=" * 60)


if __name__ == "__main__":
    main()
