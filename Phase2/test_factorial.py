import numpy as np
import math

# 测试原始错误代码
try:
    n_vals = np.arange(1, 50)
    a_n = math.factorial(n_vals) / n_vals**n_vals
    print("原始代码执行成功")
except Exception as e:
    print(f"原始代码错误: {e}")

# 测试对数方法（避免溢出）
try:
    n_vals = np.arange(1, 50)
    # 使用对数计算 a_n = n! / n^n
    log_n_factorial = np.array([sum(math.log(k) for k in range(1, n+1)) for n in n_vals])
    log_n_power = np.log(n_vals) * n_vals
    log_a_n = log_n_factorial - log_n_power
    a_n = np.exp(log_a_n)
    print(f"对数方法执行成功，a_n 的形状: {a_n.shape}")
    print(f"前5个值: {a_n[:5]}")
    print(f"后5个值: {a_n[-5:]}")
except Exception as e:
    print(f"对数方法错误: {e}")
    import traceback
    traceback.print_exc()
