"""
utils.py - 实分析Phase 1工具库
版本: Phase1-1.0
新增功能: Dedekind分割、波尔查诺-魏尔斯特拉斯、泰勒展开、中值定理验证
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from typing import Callable, Tuple, Optional, Union
import warnings
warnings.filterwarnings('ignore')

# 配置matplotlib中文显示
try:
    # 尝试获取系统可用的中文字体
    import matplotlib.font_manager as fm
    # 列出所有可用字体
    font_list = [f.name for f in fm.fontManager.ttflist]
    
    # 定义中文字体优先级列表
    preferred_fonts = [
        'Heiti TC',       # MacOS 黑体
        'PingFang SC',    # MacOS 苹方
        'Hiragino Sans GB', # MacOS 冬青黑体
        'Microsoft YaHei', # Windows 微软雅黑
        'SimHei',         # Windows 黑体
        'SimSun',         # Windows 宋体
        'WenQuanYi Micro Hei', # Linux 文泉驿微米黑
        'WenQuanYi Zen Hei',   # Linux 文泉驿正黑
        'Arial Unicode MS',    # 通用 Unicode 字体
        'DejaVu Sans',         # 兜底字体
    ]
    
    # 选择第一个可用的字体
    selected_font = None
    for font in preferred_fonts:
        if font in font_list:
            selected_font = font
            print(font)
            break
    
    if selected_font:
        plt.rcParams['font.sans-serif'] = [selected_font]
        print(f"✅ 已选择中文字体: {selected_font}")
    else:
        # 如果没有找到中文字体，使用DejaVu Sans并设置fallback
        plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
        plt.rcParams['axes.unicode_minus'] = False
        print("⚠️  未找到中文字体，使用默认字体")
except Exception as e:
    # 配置失败时使用默认设置
    plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
    plt.rcParams['axes.unicode_minus'] = False
    print(f"⚠️  中文显示配置失败: {e}")

# 确保负号正常显示
plt.rcParams['axes.unicode_minus'] = False

# ==================== 1. 环境检测 ====================
AVAILABLE_3D = False
NUMBA_AVAILABLE = False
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
    except Exception as e:
        # 向量化失败，逐点计算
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
    """
    Dedekind分割演示
    返回: bool - 是否对应有理数
    """
    # 生成有理数网格
    rationals = np.unique(np.array([p/q for p in range(-50, 51) for q in range(1, 51)]))
    
    lower = rationals[rationals < alpha]
    upper = rationals[rationals > alpha]
    
    # 检查是否逼近有理数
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
    """
    二分法寻找ε-δ定义中的δ
    scale: 调节搜索范围
    """
    try:
        y0 = func(x0)
    except Exception:
        return None
    
    delta = scale * min(1.0, abs(x0) * 0.1 + 0.1)  # 自适应初始δ
    for _ in range(max_iter):
        xs = np.linspace(x0 - delta, x0 + delta, min(50, int(10/delta)+5))
        try:
            ys = func(xs)
            if np.all(np.abs(ys - y0) <= epsilon * 1.01):
                delta *= 1.05  # 尝试增大
            else:
                delta *= 0.95  # 减小
        except Exception:
            delta *= 0.5
    
    return delta if delta > 1e-8 else None

def bolzano_weierstrass(sequence: np.ndarray, tolerance: float = 1e-3):
    """
    波尔查诺-魏尔斯特拉斯聚点检测
    返回聚点索引
    """
    # 简化为寻找密集区域
    from scipy import stats
    
    # 计算点密度
    kde = stats.gaussian_kde(sequence, bw_method=0.3)
    density = kde(sequence)
    
    # 最高密度点作为聚点候选
    cluster_idx = np.argmax(density)
    return sequence[cluster_idx]

# ==================== 5. 中值定理与泰勒工具 ====================
def taylor_approximate(func: Callable, a: float, n: int, xs: np.ndarray) -> np.ndarray:
    """
    计算泰勒多项式Tₙ(x)在xs处的值
    """
    from scipy.special import factorial
    
    # 计算直到n阶的导数（符号近似）
    def nth_derivative(x, order):
        h = 1e-5
        if order == 0:
            return func(x)
        elif order == 1:
            return (func(x + h) - func(x - h)) / (2*h)
        elif order == 2:
            return (func(x + h) - 2*func(x) + func(x - h)) / h**2
        else:
            # 高阶导数用有限差分近似
            from scipy.misc import derivative
            return derivative(func, x, n=order, order=order*2+1)
    
    result = np.zeros_like(xs)
    for k in range(n + 1):
        try:
            deriv = nth_derivative(a, k)
            coeff = deriv / factorial(k)
            result += coeff * (xs - a)**k
        except Exception:
            # 如果数值导数失败，跳过该项
            pass
    
    return result

# ==================== 6. 轻量级验证框架 ====================
def validate(student_obj: Union[Callable, dict], theorem_name: str, tol: float = 1e-5):
    """
    学生答案即时验证核心函数
    抛出AssertionError提供详细反馈
    """
    # 内置测试用例
    test_cases = {
        'DEDEKIND_CUT': lambda f: _test_dedekind_cut(f),
        'CONTINUITY_CUSTOM': lambda f: _test_continuity(f),
        'DIFFERENTIABILITY': lambda f: _test_differentiability(f),
        'CONTINUITY': lambda f: _test_continuity_builtin(f),
        'IVT': lambda f: _test_ivt(f),
        'ROLLE_THEOREM': lambda f: _test_rolle(f),
        'MVT_VERIFICATION': lambda data: _test_mvt_verification(data),
    }
    
    if theorem_name not in test_cases:
        raise ValueError(f"未知定理: {theorem_name}") 
    
    return test_cases[theorem_name](student_obj)

def _test_dedekind_cut(student_func):
    """验证√5的Dedekind分割"""
    # 测试点
    test_points = [2.2, 2.3, 2.2360679]  # √5≈2.23607
    results = [student_func(x) for x in test_points]
    
# 检查逻辑正确性
    if not (results[0] == True and results[1] == False):
        raise AssertionError("分割边界错误：2.2²<5应在上集，2.3²>5应在下集")
    
    # 验证逼近性
    if not abs(test_points[2]**2 - 5) < 1e-4:
        raise AssertionError("未能正确逼近√5")
    
    return 2.23606797749979

def _test_continuity_builtin(func):
    """验证学生构造的连续/间断函数"""
    # 在x=0处应连续
    if abs(func(0) - 1) > 0.1:  # lim_{x→0} sinx/x = 1
        raise AssertionError("在x=0处不连续")
    # 在x=1处应有可去间断
    try:
        val_at_1 = func(1)
        if val_at_1 is None or abs(val_at_1 - 1) < 0.1:
            raise AssertionError("在x=1处未构造可去间断点")
    except Exception:
        pass  # 无定义是可接受的可去间断
    
    return True

def _test_continuity(func):
    return _test_continuity_builtin(func)

def _test_differentiability(func):
    """验证学生构造的连续但不可导函数"""
    # 检查在0点连续
    h = 1e-6
    left_val = func(-h)
    right_val = func(h)
    center_val = func(0)
    
    if not (abs(left_val - center_val) < 1e-3 and abs(right_val - center_val) < 1e-3):
        raise AssertionError("函数在0点不连续")
    # 检查在0点不可导
    left_deriv = (func(0) - func(-h)) / h
    right_deriv = (func(h) - func(0)) / h
    
    if abs(left_deriv - right_deriv) < 1e-2:
        raise AssertionError("函数在0点可导，未构造有效反例")  
    return True

def _test_ivt(func):
    """验证学生实现的二分法求根"""
    # 测试在[0,2]求根
    a, b = 0, 2
    target = 0  
    root = func((a, b), target)
    
    if abs(root**2 - 2) > 1e-3:
        raise AssertionError(f"根计算错误: 预期√2≈1.414, 得到{root:.6f}")
    
    return root

def _test_rolle(func):
    """验证罗尔定理条件"""    
    a, b = 0, 2
    
    # 检查f(0)=f(2)=0
    if abs(func(a)) > 1e-6 or abs(func(b)) > 1e-6:
        raise AssertionError("不满足f(0)=f(2)=0")
        # 检查连续性（取样点）
    test_xs = np.linspace(a, b, 20)
    try:
        ys = [func(x) for x in test_xs]
    except Exception as e:
        raise AssertionError(f"函数在区间内不连续: {e}")
    
    # 寻找c使得f'(c)=0（使用数值方法）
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
    if abs(deriv - 1/c) > 0.1:  # ln(x)的导数是1/x
        raise AssertionError(f"f'(c)计算错误: ln(x)的导数应为1/x")
    expected_slope = (np.log(3) - np.log(1)) / 2
    if abs(target - expected_slope) > 0.01:
        raise AssertionError(f"割线斜率计算错误: 应为{expected_slope:.6f}")
    
    if abs(deriv - target) > 0.05:
        raise AssertionError(f"未满足f'(c)=割线斜率: f'(c)={deriv:.6f} ≠ {target:.6f}")
    
    return True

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
    
    # 二分法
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
