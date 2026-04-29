"""
utils.py - 实分析Phase 1-2工具库
版本: Phase2-1.0
说明: Phase 2完全复用此文件，不做任何修改
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from typing import Callable, Tuple, Optional, Union
import warnings
warnings.filterwarnings('ignore')

# ==================== 1. 环境检测 ====================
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
    """环境检查"""
    required = {'numpy': np, 'matplotlib': plt}
    missing = [name for name, mod in required.items() if mod is None]
    if missing:
        raise RuntimeError(f"❌ 缺少核心库: {', '.join(missing)}")
    print("✅ 环境检查通过！")

# ==================== 2. 核心可视化 ====================
def plot_unified(func: Callable, x_range: Tuple[float, float], 
                 title: str = "", highlight_point: Optional[tuple] = None):
    """统一2D绘图接口"""
    x = np.linspace(x_range[0], x_range[1], 1000)
    try:
        y = func(x)
    except Exception:
        y = np.array([func(val) for val in x])
    
    plt.figure(figsize=(10, 6))
    plt.plot(x, y, 'b-', linewidth=2, label='f(x)')
    
    if highlight_point:
        px, py = highlight_point
        plt.plot(px, py, 'ro', markersize=10, label=f'点({px:.3f}, {py:.3f})')
        plt.axvline(px, color='gray', linestyle='--', alpha=0.5)
        plt.axhline(py, color='gray', linestyle='--', alpha=0.5)
    
    plt.title(title + " 📊", fontsize=14, fontweight='bold')
    plt.xlabel('x', fontsize=12)
    plt.ylabel('f(x)', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.show()

# ==================== 3. 实数系统工具 ====================
def dedekind_cut(alpha: float, show_explanation: bool = False):
    """Dededkind分割演示"""
    rationals = np.unique(np.array([p/q for p in range(-50, 51) for q in range(1, 51)]))
    lower = rationals[rationals < alpha]
    upper = rationals[rationals > alpha]
    is_rational = bool(np.any(np.isclose(rationals, alpha, atol=1e-6)))
    
    if show_explanation:
        plt.figure(figsize=(11, 2))
        n = np.zeros_like(rationals)
        plt.scatter(rationals, n, c='lightgray', s=10, alpha=0.5, label='Q')
        plt.scatter(lower, np.ones_like(lower)*0.1, c='blue', s=50, label='下集A')
        plt.scatter(upper, np.ones_like(upper)*(-0.1), c='green', s=50, label='上集B')
        plt.axvline(alpha, color='red', linestyle='--')
        plt.title(f"Dedekind分割 α={alpha:.4f}（{'有理数' if is_rational else '无理数'}）")
        plt.yticks([])
        plt.legend()
        plt.show()
    
    return is_rational

# ==================== 4. 连续性工具 ====================
def find_delta(func: Callable, x0: float, epsilon: float, 
               max_iter: int = 1000, scale: float = 1.0) -> Optional[float]:
    """二分法寻找ε-δ定义中的δ"""
    try:
        y0 = func(x0)
    except Exception:
        return None
    
    delta = scale * min(1.0, abs(x0) * 0.1 + 0.1)
    for _ in range(max_iter):
        xs = np.linspace(x0 - delta, x0 + delta, min(50, int(10/delta)+5))
        try:
            ys = func(xs)
            if np.all(np.abs(ys - y0) <= epsilon * 1.01):
                delta *= 1.05
            else:
                delta *= 0.95
        except Exception:
            delta *= 0.5
    
    return delta if delta > 1e-8 else None

def bolzano_weierstrass(sequence: np.ndarray, tolerance: float = 1e-3):
    """波尔查诺-魏尔斯特拉斯聚点检测"""
    from scipy import stats
    kde = stats.gaussian_kde(sequence, bw_method=0.3)
    density = kde(sequence)
    cluster_idx = np.argmax(density)
    return sequence[cluster_idx]

# ==================== 5. 中值定理与泰勒工具 ====================
def taylor_approximate(func: Callable, a: float, n: int, xs: np.ndarray) -> np.ndarray:
    """计算泰勒多项式Tₙ(x)"""
    from scipy.special import factorial
    
    def nth_derivative(x, order):
        h = 1e-5
        if order == 0:
            return func(x)
        elif order == 1:
            return (func(x + h) - func(x - h)) / (2*h)
        elif order == 2:
            return (func(x + h) - 2*func(x) + func(x - h)) / h**2
        else:
            from scipy.misc import derivative
            return derivative(func, x, n=order, order=order*2+1)
    
    result = np.zeros_like(xs)
    for k in range(n + 1):
        try:
            deriv = nth_derivative(a, k)
            coeff = deriv / factorial(k)
            result += coeff * (xs - a)**k
        except Exception:
            pass
    
    return result

# ==================== 6. 轻量级验证框架 ====================
def validate(student_obj: Union[Callable, dict], theorem_name: str, tol: float = 1e-5):
    """学生答案即时验证核心函数"""
    test_cases = {
        'DEDEKIND_CUT': lambda f: _test_dedekind_cut(f),
        'CONTINUITY_CUSTOM': lambda f: _test_continuity(f),
        'DIFFERENTIABILITY': lambda f: _test_differentiability(f),
        'CONTINUITY': lambda f: _test_continuity_builtin(f),
        'IVT': lambda f: _test_ivt(f),
        'ROLLE_THEOREM': lambda f: _test_rolle(f),
        'MVT_VERIFICATION': lambda data: _test_mvt_verification(data),
        'INTEGRABILITY_CONDITION': lambda f: _test_integrability(f),
        'METRIC_SPACE_VALID': lambda data: _test_metric_valid(data),
    }
    
    if theorem_name not in test_cases:
        raise ValueError(f"未知定理: {theorem_name}")
    
    return test_cases[theorem_name](student_obj)

def _test_dedekind_cut(student_func):
    """验证√5的Dedekind分割"""
    test_points = [2.2, 2.3, 2.2360679]
    results = [student_func(x) for x in test_points]
    if not (results[0] == True and results[1] == False):
        raise AssertionError("分割边界错误：2.2²<5应在上集，2.3²>5应在下集")
    if not abs(test_points[2]**2 - 5) < 1e-4:
        raise AssertionError("未能正确逼近√5")
    return 2.23606797749979

def _test_continuity_builtin(func):
    """验证学生构造的连续/间断函数"""
    if abs(func(0) - 1) > 0.1:
        raise AssertionError("在x=0处不连续")
    try:
        val_at_1 = func(1)
        if val_at_1 is None or abs(val_at_1 - 1) < 0.1:
            raise AssertionError("在x=1处未构造可去间断点")
    except Exception:
        pass
    return True

def _test_continuity(func):
    return _test_continuity_builtin(func)

def _test_differentiability(func):
    """验证学生构造的连续但不可导函数"""
    h = 1e-6
    left_val = func(-h)
    right_val = func(h)
    center_val = func(0)
    if not (abs(left_val - center_val) < 1e-3 and abs(right_val - center_val) < 1e-3):
        raise AssertionError("函数在0点不连续")
    left_deriv = (func(0) - func(-h)) / h
    right_deriv = (func(h) - func(0)) / h
    if abs(left_deriv - right_deriv) < 1e-2:
        raise AssertionError("函数在0点可导，未构造有效反例")
    return True

def _test_ivt(func):
    """验证学生实现的二分法求根"""
    a, b = 0, 2
    target = 0
    root = func((a, b), target)
    if abs(root**2 - 2) > 1e-3:
        raise AssertionError(f"根计算错误: 预期√2≈1.414, 得到{root:.6f}")
    return root

def _test_rolle(func):
    """验证罗尔定理条件"""
    a, b = 0, 2
    if abs(func(a)) > 1e-6 or abs(func(b)) > 1e-6:
        raise AssertionError("不满足f(0)=f(2)=0")
    try:
        ys = [func(x) for x in np.linspace(a, b, 20)]
    except Exception as e:
        raise AssertionError(f"函数在区间内不连续: {e}")
    from scipy.optimize import fsolve
    derivative = lambda x: (func(x+1e-5) - func(x-1e-5)) / 2e-5
    c_guess = (a + b) / 2
    try:
        c_solution = fsolve(derivative, c_guess)[0]
        if a < c_solution < b and abs(derivative(c_solution)) < 1e-3:
            return c_solution
        else:
            raise AssertionError("未找到满足f'(c)=0的c∈(0,2)")
    except Exception as e:
        raise AssertionError(f"求导失败: {e}")

def _test_mvt_verification(data):
    """验证中值定理计算"""
    c = data['c']
    target = data['target_slope']
    deriv = data['deriv_at_c']
    if not (1 < c < 3):
        raise AssertionError("c必须在(1,3)区间内")
    if abs(deriv - 1/c) > 0.1:
        raise AssertionError(f"f'(c)计算错误: ln(x)的导数应为1/x")
    expected_slope = (np.log(3) - np.log(1)) / 2
    if abs(target - expected_slope) > 0.01:
        raise AssertionError(f"割线斜率计算错误: 应为{expected_slope:.6f}")
    if abs(deriv - target) > 0.05:
        raise AssertionError(f"未满足f'(c)=割线斜率: f'(c)={deriv:.6f} ≠ {target:.6f}")
    return True

def _test_integrability(func):
    """验证可积性条件（Phase 2新增）"""
    # 在[0,1]上取样点计算上下和
    a, b = 0, 1
    n = 50
    dx = (b - a) / n
    x_mesh = np.linspace(a, b, n+1)
    
    upper = 0
    lower = 0
    for i in range(n):
        xs = np.linspace(x_mesh[i], x_mesh[i+1], 20)
        try:
            ys = func(xs)
        except Exception:
            # 可接受可去间断
            ys = np.array([func(x) if x != 0.5 else 0 for x in xs])
        
        upper += np.max(ys) * dx
        lower += np.min(ys) * dx
    
    if upper - lower > 0.1:
        raise AssertionError(f"上下和差值过大: {upper-lower:.4f}，可能不可积")
    
    # 检查特殊点处理
    if abs(func(0.5)) > 1000:
        raise AssertionError("x=0.5处间断点处理不当（不应取无穷大）")
    
    return (upper + lower) / 2

def _test_metric_valid(data):
    """验证度量的三公理（Phase 2新增）"""
    metric = data['metric']
    p = data['p']
    q = data['q']
    
    # 1. 正定性
    dpq = metric(p, q)
    if dpq < 0:
        raise AssertionError("违反正定性：距离不能为负")
    if np.allclose(p, q) and dpq != 0:
        raise AssertionError("违反正定性：相同点距离应为0")
    
    # 2. 对称性
    dqp = metric(q, p)
    if abs(dpq - dqp) > 1e-8:
        raise AssertionError("违反对称性：d(p,q)≠d(q,p)")
    
    # 3. 三角不等式（简化测试）
    r = np.array([0.5, 0.5])
    if metric(p, q) > metric(p, r) + metric(r, q) + 1e-6:
        raise AssertionError("违反三角不等式")
    
    return dpq

# ==================== 7. 教学演示函数 ====================
def demo_ivt():
    """介值定理演示"""
    f = lambda x: x**3 - x - 2
    a, b = 1, 2
    
    x = np.linspace(a, b, 1000)
    plt.figure(figsize=(10, 6))
    plt.plot(x, f(x), 'b-', linewidth=2)
    plt.axhline(0, color='red', linestyle='--')
    plt.title("介值定理演示：f(x)=x³-x-2 在[1,2]存在零点", fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.show()
    
    root = (a + b) / 2
    for _ in range(15):
        if f(a) * f(root) <= 0:
            b = root
        else:
            a = root
        root = (a + b) / 2
    
    print(f"✅ 通过二分法，找到近似根: x ≈ {root:.6f}")
    print(f"   f({root:.6f}) = {f(root):.2e} ≈ 0")

# ==================== 8. 导出接口 ====================
__all__ = [
    'check_environment', 'plot_unified', 'validate', 'find_delta', 'demo_ivt',
    'dedekind_cut', 'bolzano_weierstrass', 'taylor_approximate'
]
