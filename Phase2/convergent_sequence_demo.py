import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['PingFang SC', 'Heiti TC', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 定义度量空间的下拉菜单
metric_dropdown = widgets.Dropdown(
    options=[
        ('欧氏度量', lambda x,y: np.sqrt(np.sum((x-y)**2))),
        ('曼哈顿度量', lambda x,y: np.sum(np.abs(x-y))),
        ('上确界度量', lambda x,y: np.max(np.abs(x-y))),
        ('加权欧氏', lambda x,y,w=2: np.sqrt(np.sum(w*(x-y)**2)))
    ],
    description='度量:'
)

sequence_slider = widgets.IntSlider(value=10, min=5, max=50, step=1, description='序列长度:')

# 原序列分析函数
def original_sequence_analysis(seq_length):
    """分析原始螺旋序列"""
    t = np.linspace(0, 2*np.pi, seq_length)
    sequence = np.column_stack([[
        (1 - 1/(i+1)) * np.cos(t[i]) for i in range(seq_length)
    ], [
        (1 - 1/(i+1)) * np.sin(t[i]) for i in range(seq_length)
    ]])
    return sequence

# 新的收敛序列探索器
def convergent_sequence_explorer(metric, seq_length):
    """交互式度量空间分析 - 收敛柯西列演示"""
    # 生成收敛序列: (1 + 1/(i+1), 1 + 1/(i+1)) 收敛到(1,1)
    x_coords = np.array([1 + 1/(i+1) for i in range(seq_length)])
    y_coords = np.array([1 + 1/(i+1) for i in range(seq_length)])
    sequence = np.column_stack((x_coords, y_coords))
    limit_point = np.array([1, 1])
    
    # 计算两两距离矩阵（仅显示前10个点）
    n_show = min(10, seq_length)
    dist_matrix = np.zeros((n_show, n_show))
    for i in range(n_show):
        for j in range(n_show):
            dist_matrix[i,j] = metric(sequence[i], sequence[j])
    
    # 可视化
    fig = plt.figure(figsize=(15, 5))
    
    # 左：序列轨迹
    ax1 = plt.subplot(131)
    x_coords, y_coords = sequence[:,0], sequence[:,1]
    ax1.plot(x_coords, y_coords, 'b-', linewidth=1, alpha=0.5)
    ax1.scatter(x_coords, y_coords, 
               c=range(seq_length), cmap='viridis', s=50, zorder=5)
    ax1.scatter([limit_point[0]], [limit_point[1]], 
               c='red', s=150, marker='x', label=f"极限点{limit_point}", zorder=6)
    ax1.set_title("收敛序列轨迹")
    ax1.set_xlabel('x')
    ax1.set_ylabel('y')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # 设置合适的坐标轴范围
    x_min, x_max = np.min(x_coords) - 0.2, np.max(x_coords) + 0.2
    y_min, y_max = np.min(y_coords) - 0.2, np.max(y_coords) + 0.2
    ax1.set_xlim(x_min, x_max)
    ax1.set_ylim(y_min, y_max)
    
    # 中：距离矩阵热图
    ax2 = plt.subplot(132)
    im = ax2.imshow(dist_matrix, cmap='coolwarm', interpolation='nearest')
    ax2.set_title("两两距离矩阵")
    ax2.set_xlabel('索引j')
    ax2.set_ylabel('索引i')
    plt.colorbar(im, ax=ax2, fraction=0.046, pad=0.04)
    
    # 右：柯西性检测
    ax3 = plt.subplot(133)
    # 计算尾段最大距离
    tail_sizes = range(2, seq_length+1)
    max_dists = []
    for k in tail_sizes:
        tail = sequence[-k:]
        dists = []
        for i in range(len(tail)):
            for j in range(i+1, len(tail)):
                dists.append(metric(tail[i], tail[j]))
        max_dists.append(max(dists) if dists else 0)
    
    ax3.plot(list(tail_sizes), max_dists, 'r-o', linewidth=2)
    ax3.axhline(y=0.1, color='g', linestyle='--', alpha=0.7, label='柯西阈值(0.1)')
    ax3.set_title("柯西性检测（尾段最大距离）")
    ax3.set_xlabel('尾段长度k')
    ax3.set_ylabel('max d(x_m, x_n)')
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    
    # 判断柯西
    is_cauchy = max_dists[-1] < 0.1 if max_dists else False
    status_color = 'green' if is_cauchy else 'red'
    status_text = "柯西列（收敛）" if is_cauchy else "非柯西列（发散）"
    
    # 添加状态文本
    ax3.text(0.5, 0.95, status_text, transform=ax3.transAxes, ha='center', va='top',
             bbox=dict(boxstyle="round", facecolor=status_color, alpha=0.3),
             fontsize=12, color='white' if is_cauchy else 'black', fontweight='bold')
    
    plt.tight_layout()
    plt.show()
    
    print(f"序列长度: {seq_length}")
    print(f"前3个点: {sequence[:3]}")
    print(f"尾3个点: {sequence[-3:]}")
    print(f"尾段最大距离: {max_dists[-1]:.6f} {'(<0.1)' if is_cauchy else '(≥0.1)'}")
    print(f"结论: {status_text}")

# 运行交互探索器
widgets.interact(convergent_sequence_explorer, metric=metric_dropdown, seq_length=sequence_slider)
