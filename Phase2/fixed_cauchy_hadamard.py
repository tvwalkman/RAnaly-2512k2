# 单元格3: Level 1 - Cauchy-Hadamard公式验证
import math
import numpy as np
import matplotlib.pyplot as plt

def cauchy_hadamard_demo():
    print("=== Cauchy-Hadamard 公式 ===")
    print("R = 1 / limsup |a_n|^(1/n)")
    
    # 实际演示 Σ (n! x^n)/n^n
    n_vals = np.arange(1, 50)
    # a_n = np.math.factorial(n_vals) / n_vals**n_vals  # 简化计算
    # 使用对数方法计算避免溢出和类型错误
    log_n_factorial = np.array([sum(math.log(k) for k in range(1, n+1)) for n in n_vals])
    log_n_power = np.log(n_vals) * n_vals
    log_a_n = log_n_factorial - log_n_power
    a_n = np.exp(log_a_n)  # 计算 a_n = n! / n^n
    # 使用比值法演示：|a_{n+1}/a_n|
    ratios = np.abs(a_n[1:]/a_n[:-1])
    R_est = 1/np.median(ratios)
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(n_vals[1:], ratios, 'b-o', linewidth=2)
    ax.axhline(1/R_est, color='r', linestyle='--', label=f'limsup ≈ {1/R_est:.4f}')
    ax.set_title(f"收敛半径估计: R≈{R_est:.2f}")
    ax.set_xlabel('n')
    ax.set_ylabel('|a_{n+1}/a_n|')
    ax.legend()
    plt.show()

cauchy_hadamard_demo()