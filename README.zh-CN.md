# RAnaly-2512k2 实分析交互教学项目

[English](README.md) | [简体中文](README.zh-CN.md)

本仓库包含实分析课程的分阶段交互式 Notebook、工具库与自动化验收脚本，用于课堂演示与学生自学。

## 项目概览
- **阶段式课程**：Phase 1-4 覆盖第1-16章，逐步从基础分析到应用综合。
- **交互与可视化**：ipywidgets + Matplotlib，Phase 2 额外提供 Plotly 3D 可视化。
- **即时验证**：内置 `validate()` 轻量验证器，支持教学闭环。
- **可选增强**：Phase 3 支持声音合成（可选依赖 `sounddevice`）。

## 目录结构
- `Phase1/`：第1-4章基础分析（Notebook + `utils.py` + 测试脚本）
- `Phase2/`：第5-9章积分与度量空间（Notebook + 3D可视化 + 测试脚本）
- `Phase3/`：第10-13章高级分析工具（Notebook + 声音合成可选）
- `Phase4/`：第14-16章应用与综合（Notebook）
- `Modeling-33/`：建模实验室生成器与说明
- `requirements.txt`：基础依赖版本锁定

## 环境与依赖
### 推荐环境
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 分阶段依赖
```bash
# Phase 1
pip install -r Phase1/requirements.txt

# Phase 2
pip install -r Phase2/requirements.txt

# Phase 3
pip install -r Phase3/requirements.txt
```

注：Phase 2 的依赖版本面向 Python 3.12 兼容；其余阶段通常在 Python 3.11/3.10 下也可运行。

## 快速开始
### 打开教学 Notebook
```bash
jupyter notebook Phase1/RealAnalysis_Phase1.ipynb
jupyter notebook Phase2/RealAnalysis_Phase2.ipynb
jupyter notebook Phase3/RealAnalysis_Phase3.ipynb
jupyter notebook Phase4/RealAnalysis_Phase4.ipynb
```

### Modeling-33 生成实验 Notebook
```bash
python Modeling-33/generator.py
jupyter notebook mathematical_modeling_lab.ipynb
```

### 环境自检
```bash
python -c "import Phase1.utils as u; u.check_environment()"
```

## 测试与验收
```bash
# 仓库一键验收
python test_mvp.py
python test_mvp.py --all  # 包含 Modeling-33 生成器

# Phase 1
python Phase1/test_mvp_phase1.py

# Phase 2
python Phase2/test_mvp_phase2.py --all

# Phase 3
python Phase3/test_mvp_phase3.py --all
```

提示：可使用 `python test_mvp.py --all` 一键验收，也可按需单独运行各 Phase 脚本。

## 备注
- **中文字体**：Notebook 中默认配置 `PingFang SC/Heiti TC/Microsoft YaHei`。
- **声音功能**：Phase 3 的 `generate_audio()` 依赖 `sounddevice`，未安装时自动降级。
- **性能约束**：交互控件数量、采样点数量与动画帧数均按教学实时性控制。
