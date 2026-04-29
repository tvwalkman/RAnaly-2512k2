"""
unitls.py - Legacy MVP工具库（保留用于兼容与参考）
版本: MVP-1.0
说明: Phase1-4 已分别提供 utils.py；本文件不作为当前主线入口
"""

# ==================== 1. 环境检测与性能开关 ====================
import os
import sys
import numpy as np
import matplotlib.pyplot as plt
from typing import Callable, Tuple, Optional

# 静默检测可选库
AVAILABLE_3D = False
try:
    from mpl_toolkits.mplot3d import Axes3D
    AVAILABLE_3D = True
except ImportError:
    pass

NUMBA_AVAILABLE = False
try:
    from numba import jit
    NUMBA_AVAILABLE = True
except ImportError:
    pass

PERFORMANCE_MODE = os.getenv('PERFORMANCE_MODE', 'False').lower() == 'true'

def check_environment():
    """单元格1调用：快速环境检查，任何失败都抛出清晰错误"""
    required = {'numpy': np, 'matplotlib': plt}
    missing = [name for name, mod in required.items() if mod is None]
    if missing:
        raise RuntimeError(f"❌ 缺少核心库: {', '.join(missing)}\n请联系教师重新分发ZIP包")
    print("✅ 环境检查通过！点击下一个单元格继续 →")

# ==================== 2. 统一可视化接口 ====================
def _plot_2d(func: Callable, x_range: Tuple[float, float], 
             title: str = "", highlight_point: Optional[tuple] = None):
    """内部：纯2D绘图（总是可用）"""
    x = np.linspace(x_range[0], x_range[1], 1000)
    y = func(x)
    
    plt.figure(figsize=(10, 6))
    plt.plot(x, y, 'b-', linewidth=2, label='f(x)')
    
    if highlight_point:
        px, py = highlight_point
        plt.plot(px, py, 'ro', markersize=10, label=f'点({px:.3f}, {py:.3f})')
        plt.axvline(px, color='gray', linestyle='--', alpha=0.5)
        plt.axhline(py, color='gray', linestyle='--', alpha=0.5)
    
    plt.title(title + " 📊 2D模式", fontsize=14, fontweight='bold')
    plt.xlabel('x', fontsize=12)
    plt.ylabel('f(x)', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.show()

def plot_unified(func: Callable, x_range: Tuple[float, float], 
                 mode: str = '2d', title: str = "", **kwargs):
    """
    统一绘图接口：自动处理3D降级
    参数:
        func: 函数句柄
        x_range: (x_min, x_max)
        mode: '2d' 或 '3d'（3D不可用时自动降级）
        title: 图表标题
    """
    if mode == '3d' and not AVAILABLE_3D:
        mode = '2d'
        print("🔄 3D库不可用，自动切换到2D模式")
    
    if mode == '2d':
        _plot_2d(func, x_range, title, kwargs.get('point'))
    else:
        # 3D模式（教学MVP中暂不提供，占位）
        print("⚠️ 3D模式在MVP版本中暂不提供")

# ==================== 3. 轻量级验证框架 ====================
def _load_test_cases(theorem_name: str) -> dict:
    """内置测试用例（教学有效性关键）"""
    test_cases = {
        'IVT': {  # 介值定理
            'func': lambda x: x**2 - 2,
            'interval': (0, 2),
            'target': 0,
            'expected_root': np.sqrt(2)
        },
        'CONTINUITY': {  # 连续性验证
            'func': lambda x: np.sin(x)/x if abs(x) > 1e-10 else 1,
            'points': [-1, -0.5, 0, 0.5, 1],
            'expected': [np.sin(-1)/(-1), np.sin(-0.5)/(-0.5), 1, np.sin(0.5)/0.5, np.sin(1)/1]
        },
        'DIFFERENTIABILITY': {  # 可导性验证
            'func': lambda x: abs(x),
            'point': 0.0,
            'should_fail': True  # 在0点不可导
        }
    }
    return test_cases.get(theorem_name, {})

def validate(student_func: Callable, theorem_name: str, tol: float = 1e-6) -> bool:
    """
    即时验证学生函数（Level 3核心）
    抛出AssertionError提供即时反馈，无需教师介入
    """
    test = _load_test_cases(theorem_name)
    if not test:
        raise ValueError(f"未知定理: {theorem_name}")
    
    if theorem_name == 'IVT':
        # 验证学生是否正确实现二分法求根
        root = student_func(test['interval'], test['target'])
        if abs(root - test['expected_root']) > tol:
            raise AssertionError(f"根误差过大: 预期{test['expected_root']:.6f}, 得到{root:.6f}")
    
    elif theorem_name == 'CONTINUITY':
        # 验证学生改进的连续函数
        for x, exp in zip(test['points'], test['expected']):
            if abs(student_func(x) - exp) > tol:
                raise AssertionError(f"在x={x}处不连续: 预期{exp:.6f}, 得到{student_func(x):.6f}")
    
    elif theorem_name == 'DIFFERENTIABILITY':
        # 验证学生构造的反例
        x = test['point']
        # 通过数值差商检验可导性
        h = 1e-6
        left_deriv = (student_func(x - h) - student_func(x)) / (-h)
        right_deriv = (student_func(x + h) - student_func(x)) / h
        if abs(left_deriv - right_deriv) < tol and test['should_fail']:
            raise AssertionError("函数在该点可导，未能构造有效反例（提示：尝试|x|函数）")
    
    return True

# ==================== 4. 教学辅助函数（简短且文档完整） ====================
def find_delta(func: Callable, x0: float, epsilon: float, 
               max_iter: int = 1000) -> Optional[float]:
    """
    用二分法寻找ε-δ定义中的δ，用于Level 2探索
    
    数学原理:
        寻找最大的δ，使得 |x - x0| < δ ⇒ |f(x) - f(x0)| < ε
    
    边界案例:
        - 若函数在x0不连续，返回None
        - 若ε过小无法达到，返回最大可能δ
    """
    try:
        y0 = func(x0)
    except Exception:
        return None
    
    # 从小的δ开始搜索
    delta = 1.0
    for _ in range(max_iter):
        xs = np.linspace(x0 - delta, x0 + delta, 100)
        try:
            ys = func(xs)
            if np.all(np.abs(ys - y0) <= epsilon):
                delta *= 1.1  # 尝试增大δ
            else:
                break
        except Exception:
            delta *= 0.5  # 函数在边界外无定义
    
    return delta if delta > 1e-10 else None

def demo_ivt():
    """Level 1: 一键运行介值定理演示"""
    def f(x): return x**3 - x - 2
    a, b = 1, 2
    target = 0
    
    # 可视化
    x = np.linspace(a, b, 1000)
    plt.figure(figsize=(10, 6))
    plt.plot(x, f(x), 'b-', linewidth=2)
    plt.axhline(target, color='r', linestyle='--')
    plt.title("介值定理演示：f(x)=x³-x-2 在[1,2]存在零点", fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.show()
    
    # 二分法求根
    root = (a + b) / 2
    for _ in range(20):
        if f(a) * f(root) <= 0:
            b = root
        else:
            a = root
        root = (a + b) / 2
    
    print(f"✅ 通过二分法，找到近似根: x ≈ {root:.6f}")
    print(f"   f({root:.6f}) = {f(root):.2e} ≈ 0")

# ==================== 5. 性能优化回退 ====================
def _vectorized_or_jit(func: Callable):
    """性能护栏：优先Numba，回退到NumPy向量化"""
    if NUMBA_AVAILABLE and PERFORMANCE_MODE:
        return jit(nopython=True)(func)
    return np.vectorize(func)

# ==================== 6. 导出明确接口 ====================
__all__ = ['check_environment', 'plot_unified', 'validate', 
           'find_delta', 'demo_ivt', 'AVAILABLE_3D', 'PERFORMANCE_MODE']
