import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display

# 原代码分析和柯西序列演示

def analyze_original_sequence():
    """分析原代码中的序列"""
    print("=== 原代码中的序列分析 ===")
    
    # 生成序列
    seq_length = 20
    t = np.linspace(0, 2*np.pi, seq_length)
    sequence = np.column_stack([
        [(1 - 1/(i+1)) * np.cos(t[i]) for i in range(seq_length)],
        [(1 - 1/(i+1)) * np.sin(t[i]) for i in range(seq_length)]
    ])
    
    # 计算尾段距离
    print(f"序列长度: {seq_length}")
    print(f"前3个点: {sequence[:3]}")
    print(f"后3个点: {sequence[-3:]}")
    
    # 计算极限点距离
    limit_point = np.array([0, 0])
    distances_to_limit = [np.sqrt(np.sum((point - limit_point)**2)) for point in sequence]
    print(f"到原点的距离: {distances_to_limit[-3:]}")
    
    # 可视化序列
    plt.figure(figsize=(10, 5))
    plt.subplot(121)
    plt.plot(sequence[:, 0], sequence[:, 1], 'b-', alpha=0.5)
    plt.scatter(sequence[:, 0], sequence[:, 1], c=range(seq_length), cmap='viridis')
    plt.scatter([0], [0], c='red', s=100, marker='x', label='极限点(0,0)')
    plt.title("原螺旋序列")
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # 计算尾段最大距离
    plt.subplot(122)
    tail_sizes = range(2, seq_length+1)
    max_dists = []
    
    # 使用欧氏度量
    metric = lambda x, y: np.sqrt(np.sum((x-y)**2))
    
    for k in tail_sizes:
        tail = sequence[-k:]
        dists = []
        for i in range(len(tail)):
            for j in range(i+1, len(tail)):
                dists.append(metric(tail[i], tail[j]))
        max_dists.append(max(dists) if dists else 0)
    
    plt.plot(list(tail_sizes), max_dists, 'r-o')
    plt.axhline(y=0.1, color='gray', linestyle='--', label='阈值0.1')
    plt.title("尾段最大距离")
    plt.xlabel('尾段长度k')
    plt.ylabel('max d(x_m, x_n)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()
    
    return sequence

def cauchy_sequence_demo():
    """演示一个明确的柯西序列"""
    print("\n=== 明确的柯西序列演示 ===")
    
    # 定义一个线性收敛到点(1, 1)的序列
    def create_cauchy_sequence(seq_length):
        """创建一个柯西序列：(1 + 1/(n+1), 1 + 1/(n+1))"""
        sequence = []
        for i in range(seq_length):
            x = 1 + 1/(i+1)
            y = 1 + 1/(i+1)
            sequence.append([x, y])
        return np.array(sequence)
    
    # 创建度量下拉菜单
    metric_dropdown = widgets.Dropdown(
        options=[
            ('欧氏度量', lambda x,y: np.sqrt(np.sum((x-y)**2))),
            ('曼哈顿度量', lambda x,y: np.sum(np.abs(x-y))),
            ('上确界度量', lambda x,y: np.max(np.abs(x-y))),
            ('加权欧氏', lambda x,y,w=2: np.sqrt(np.sum(w*(x-y)**2))),
        ],
        description='度量:'
    )
    
    sequence_slider = widgets.IntSlider(value=20, min=5, max=50, step=1, description='序列长度:')
    
    def explore_cauchy_sequence(metric, seq_length):
        """交互式探索柯西序列"""
        # 生成序列
        sequence = create_cauchy_sequence(seq_length)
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
        ax1.scatter(limit_point[0], limit_point[1], c='red', s=150, marker='x', 
                   linewidth=3, label="极限点(1,1)", zorder=6)
        ax1.set_title("柯西序列轨迹" )
        ax1.set_xlabel('x')
        ax1.set_ylabel('y')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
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
        ax3.axhline(y=0.1, color='gray', linestyle='--', label='阈值0.1')
        ax3.set_title("柯西性检测（尾段最大距离）")
        ax3.set_xlabel('尾段长度k')
        ax3.set_ylabel('max d(x_m, x_n)')
        ax3.grid(True, alpha=0.3)
        ax3.legend()
        
        # 判断柯西
        is_cauchy = max_dists[-1] < 0.1 if max_dists else False
        status_color = 'green' if is_cauchy else 'red'
        
        # 添加状态文本
        status_text = "柯西列" if is_cauchy else "非柯西列"
        ax3.text(0.5, 0.95, status_text, 
                 transform=ax3.transAxes, 
                 ha='center', 
                 va='top',
                 bbox=dict(boxstyle="round", facecolor=status_color, alpha=0.3),
                 fontsize=12, 
                 color='white' if is_cauchy else 'black', 
                 fontweight='bold')
        
        plt.tight_layout()
        plt.show()
        
        print(f"序列长度: {seq_length}")
        print(f"前3个点: {sequence[:3]}")
        print(f"后3个点: {sequence[-3:]}")
        print(f"尾段最大距离: {max_dists[-1]:.4f} {'(<0.1)' if is_cauchy else '(≥0.1)'}")
        print(f"结论: {'柯西列（可能收敛）' if is_cauchy else '非柯西列（发散）'}")
    
    widgets.interact(explore_cauchy_sequence, metric=metric_dropdown, seq_length=sequence_slider)

# 运行分析和演示
if __name__ == "__main__":
    original_sequence = analyze_original_sequence()
    cauchy_sequence_demo()
