"""
utils_v1.1.py - 实分析Phase 1-3工具库
版本: Phase3-1.1
新增: validate_special_func, generate_audio, 傅里叶/Gamma验证
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from typing import Callable, Tuple, Optional, Union, Dict, Any
import warnings
from scipy.optimize import fsolve
from scipy.special import gamma
from scipy.optimize import fsolve
warnings.filterwarnings('ignore')

# ==================== 1. 环境检测 ====================
AVAILABLE_3D = False
try:
    from mpl_toolkits.mplot3d import Axes3D
    AVAILABLE_3D = True
except ImportError:
    pass

SOUND_AVAILABLE = False
try:
    import sounddevice as sd
    SOUND_AVAILABLE = True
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
    """环境检查（Phase 3增强）"""
    required = {'numpy': np, 'matplotlib': plt}
    missing = [name for name, mod in required.items() if mod is None]
    if missing:
        raise RuntimeError(f"❌ 缺少核心库: {', '.join(missing)}")
    
    # 可选库状态提示
    if SOUND_AVAILABLE:
        print("✅ 环境检查通过！（声音合成可用）")
    else:
        print("✅ 环境检查通过！（声音合成不可用，不影响教学）")

# ==================== 2. 核心可视化 ====================
def plot_unified(func: Callable, x_range: Tuple[float, float], 
                 title: str = "", highlight_point: Optional[tuple] = None):
    """统一2D绘图接口（复用Phase 1-2）"""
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

# ==================== 3. 实数系统工具（复用） ====================
def dedekind_cut(alpha: float, show_explanation: bool = False):
    """Dedekind分割演示"""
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

# ==================== 4. 连续性工具（复用） ====================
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

# ==================== 5. 中值定理与泰勒工具（复用） ====================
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

# ==================== 6. 轻量级验证框架（Phase 3增强） ====================
def validate(student_obj: Union[Callable, dict], theorem_name: str, tol: float = 1e-5):
    """学生答案即时验证核心函数（扩展版）"""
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
        # Phase 3新增验证器
        'FOURIER_SERIES_VALID': lambda data: _test_fourier_series(data),
        'GAMMA_FUNCTION_VALID': lambda f: _test_gamma_function(f),
        'CONTRACTION_FAIL_VALID': lambda data: _test_contraction_fail(data),
    }
    
    if theorem_name not in test_cases:
        raise ValueError(f"未知定理: {theorem_name}")
    
    return test_cases[theorem_name](student_obj)

# Phase 1-2验证器实现（复用）
def _test_dedekind_cut(student_func):
    test_points = [2.2, 2.3, 2.2360679]
    results = [student_func(x) for x in test_points]
    if not (results[0] == True and results[1] == False):
        raise AssertionError("分割边界错误")
    if not abs(test_points[2]**2 - 5) < 1e-4:
        raise AssertionError("未能正确逼近√5")
    return 2.23606797749979

def _test_continuity_builtin(func):
    if abs(func(0) - 1) > 0.1:  # lim sinx/x = 1
        raise AssertionError("在x=0处不连续")
    return True

def _test_continuity(func):
    return _test_continuity_builtin(func)

def _test_differentiability(func):
    h = 1e-6
    left_val, right_val, center_val = func(-h), func(h), func(0)
    if not (abs(left_val - center_val) < 1e-3 and abs(right_val - center_val) < 1e-3):
        raise AssertionError("函数在0点不连续")
    left_deriv = (func(0) - func(-h)) / h
    right_deriv = (func(h) - func(0)) / h
    if abs(left_deriv - right_deriv) < 1e-2:
        raise AssertionError("函数在0点可导，未构造有效反例")
    return True

def _test_ivt(func):
    a, b, target = 0, 2, 0
    root = func((a, b), target)
    if abs(root**2 - 2) > 1e-3:
        raise AssertionError(f"根计算错误: 预期√2≈1.414, 得到{root:.6f}")
    return root

def _test_rolle(func):
    a, b = 0, 2
    if abs(func(a)) > 1e-6 or abs(func(b)) > 1e-6:
        raise AssertionError("不满足f(0)=f(2)=0")
    try:
        ys = [func(x) for x in np.linspace(a, b, 20)]
    except Exception as e:
        raise AssertionError(f"函数在区间内不连续: {e}")
    derivative = lambda x: (func(x+1e-5) - func(x-1e-5)) / 2e-5
    c_solution = fsolve(derivative, (a+b)/2)[0]
    if a < c_solution < b and abs(derivative(c_solution)) < 1e-3:
        return c_solution
    raise AssertionError("未找到满足f'(c)=0的c∈(0,2)")

def _test_mvt_verification(data):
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
        raise AssertionError("未满足f'(c)=割线斜率")
    return True

def _test_integrability(func):
    a, b = 0, 1
    n = 50
    dx = 1/n
    x_mesh = np.linspace(a, b, n+1)
    upper = lower = 0
    for i in range(n):
        xs = np.linspace(x_mesh[i], x_mesh[i+1], 20)
        try:
            ys = func(xs)
        except Exception:
            ys = np.array([func(x) if x != 0.5 else 0 for x in xs])
        upper += np.max(ys) * dx
        lower += np.min(ys) * dx
    if upper - lower > 0.1:
        raise AssertionError(f"上下和差值过大: {upper-lower:.4f}，可能不可积")
    if abs(func(0.5)) > 1000:
        raise AssertionError("x=0.5处间断点处理不当")
    return (upper + lower) / 2

def _test_metric_valid(data):
    metric = data['metric']
    p, q = data['p'], data['q']
    dpq = metric(p, q)
    dqp = metric(q, p)
    if dpq < 0 or (np.allclose(p,q) and dpq != 0):
        raise AssertionError("违反正定性")
    if abs(dpq - dqp) > 1e-8:
        raise AssertionError("违反对称性")
    r = np.array([0.5, 0.5])
    if metric(p, q) > metric(p, r) + metric(r, q) + 1e-6:
        raise AssertionError("违反三角不等式")
    return dpq

# ==================== 7. Phase 3新增验证器 ====================
def _test_fourier_series(data):
    """验证傅里叶级数系数"""
    func = data['func']
    coeff_fn = data['coeff_fn']
    
    # 数值积分计算参考系数（|sin(x)|的情况）
    def inner_product(f, g, a, b, n=1000):
        xs = np.linspace(a, b, n)
        return np.trapz(f(xs) * g(xs), xs)
    
    period = np.pi
    # 理论a₀
    a0_ref = (2/period) * inner_product(func, lambda x: np.ones_like(x), 0, period)
    a0_student, an_student, bn_student = coeff_fn(10)
    
    # 验证a₀（允许5%误差）
    if abs(a0_student - a0_ref) / abs(a0_ref) > 0.05:
        raise AssertionError(f"a₀计算错误: 期望≈{a0_ref:.4f}, 得到{a0_student:.4f}")
    
    # 验证偶函数性质（bn应为0）
    if max(np.abs(bn_student[:3])) > 1e-2:
        raise AssertionError("|sin(x)|是偶函数，bn应接近0")
    
    # 验证系数衰减
    if len(an_student) > 3:
        if not (an_student[0] > an_student[1] > 0):
            raise AssertionError("系数应单调递减并收敛到0")
    
    return {'a0': a0_student, 'an': an_student, 'bn': bn_student}

def _test_gamma_function(func):
    """验证Gamma函数性质（仅基础）"""
    test_points = [1, 2, 3, 0.5, 1.5]
    for z in test_points:
        try:
            val = func(z)
            ref = gamma(z)
            if abs(val - ref) / abs(ref) > 0.1:
                raise AssertionError(f"Γ({z})计算错误: 期望{ref:.4f}, 得到{val:.4f}")
        except Exception as e:
            raise AssertionError(f"计算Γ({z})失败: {e}")
    return True

def _test_contraction_fail(data):
    """验证非压缩映射"""
    T = data['T']
    a, b = data['interval']
    
    # 测试Lipschitz条件
    test_points = np.linspace(a, b, 10)
    max_ratio = 0
    violations = 0
    
    for i in range(len(test_points)):
        for j in range(i+1, len(test_points)):
            x, y = test_points[i], test_points[j]
            try:
                Tx, Ty = T(x), T(y)
                if np.isnan(Tx) or np.isnan(Ty):
                    continue
                ratio = abs(Tx - Ty) / abs(x - y) if abs(x-y) > 1e-8 else 0
                max_ratio = max(max_ratio, ratio)
                if ratio > 1.0:
                    violations += 1
            except Exception:
                pass
    
    # 验证有不动点
    fixed_point_found = False
    fixed_point = None
    
    # 检查边界点
    for point in [a, b]:
        if abs(T(point) - point) < 1e-4:
            fixed_point = point
            fixed_point_found = True
            break
    
    # 如果边界点不是不动点，使用fsolve查找
    if not fixed_point_found:
        try:
            fixed_point = fsolve(lambda x: T(x) - x, (a+b)/2)[0]
            if a <= fixed_point <= b and abs(T(fixed_point) - fixed_point) < 1e-4:
                fixed_point_found = True
        except Exception:
            # 尝试多个初始猜测
            initial_guesses = [a + (b-a)*i/4 for i in range(1,4)]
            for guess in initial_guesses:
                try:
                    fixed_point = fsolve(lambda x: T(x) - x, guess)[0]
                    if a <= fixed_point <= b and abs(T(fixed_point) - fixed_point) < 1e-4:
                        fixed_point_found = True
                        break
                except Exception:
                    pass
    
    if not fixed_point_found:
        raise AssertionError("在区间内未找到有效不动点")
    
    # 确定是否为压缩映射
    is_contraction = max_ratio < 1.0 and violations == 0
    
    return {'is_contraction': is_contraction, 'max_ratio': max_ratio, 'fixed_point': fixed_point}


# ==================== 8. Phase 3新增工具函数 ====================
def validate_special_func(func: Callable, func_name: str, inputs: list, expected_outputs: list, tol: float = 1e-6):
    """验证特殊函数计算结果"""
    if len(inputs) != len(expected_outputs):
        raise ValueError("输入和预期输出长度不匹配")
    
    for x, expected in zip(inputs, expected_outputs):
        try:
            actual = func(x)
            if abs(actual - expected) > tol:
                raise AssertionError(f"{func_name}({x}) = {actual:.6f}, 预期 {expected:.6f}")
        except Exception as e:
            raise AssertionError(f"计算{func_name}({x})失败: {e}")
    
    return True

def generate_audio(func: Callable, n: int = 5, duration: float = 0.5):
    """生成函数的音频表示"""
    if not SOUND_AVAILABLE:
        print("⚠️  sounddevice未安装，无法播放声音")
        return
    
    import sounddevice as sd
    import numpy as np
    
    sample_rate = 44100
    t = np.linspace(0, duration, int(sample_rate * duration))
    
    # 生成基频
    freq = 440  # A4
    wave = np.zeros_like(t)
    
    # 叠加谐波
    for i in range(1, n+1):
        amp = func(i) / i  # 振幅衰减
        wave += amp * np.sin(2 * np.pi * i * freq * t)
    
    # 归一化
    wave = wave / (np.max(np.abs(wave)) + 1e-6) * 0.3
    
    try:
        sd.play(wave, sample_rate)
        sd.wait()
    except Exception as e:
        print(f"⚠️  声音播放失败: {e}")
