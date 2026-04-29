# PROJECT_DESCRIPTION（项目详细说明）

## 1. 项目定位与目标

RAnaly-2512k2 是一个面向“实分析（Real Analysis）”课程的交互式教学仓库，核心交付物是按章节组织的 Jupyter Notebook（Phase 1-4）以及与之配套的工具库（utils）和自动化验收脚本（test_mvp_phase*.py）。项目意图是把抽象定理的学习过程拆解为可重复的课堂闭环：

- 动机（动机/直觉/反例）→
- 交互（滑块/按钮/动画/可视化）→
- 验证（轻量 validate，即时反馈）→
- 总结（清单与下一步）

除实分析主线外，仓库还包含一个独立的“数学建模实验室”生成器（Modeling-33），用于生成一个自包含 Notebook 并在其中提供环境检测、自动安装、章节折叠、测验进度与 PDF 例题验证等机制。

## 2. 目标用户与使用场景

- 教师（课堂演示/备课/验收）
  - 通过自动化脚本快速确认 Notebook 的“章节结构、交互数量、验证闭环、性能护栏”等是否达标。
  - 在课堂中以“Run All + 交互控件”方式讲解定理、演示反例与数值实验。
- 学生（自学/作业自检）
  - 在 Notebook 的 Level 3 构造题中提交函数/对象，并通过 `validate()` 获得即时反馈与错误信息。

## 3. 交付物与目录结构（代码级）

仓库根目录与子目录的核心交付物如下：

- `Phase1/`：第1-4章（基础分析框架）
  - `RealAnalysis_Phase1.ipynb`：主教学 Notebook（导入 `utils` 并调用交互演示与验证）。
  - `utils.py`：Phase1 工具库（字体配置、绘图、定理演示、验证框架）。
  - `requirements.txt`：Phase1 依赖锁定。
  - `test_mvp_phase1.py`：Phase1 自动化验收脚本（功能/教学结构/数学抽检）。
- `Phase2/`：第5-9章（积分与度量空间）
  - `RealAnalysis_Phase2.ipynb`：主教学 Notebook。
  - `utils.py`：Phase2 工具库（声明“Phase2 完全复用此文件”，并扩展验证项）。
  - `test_mvp_phase2.py`：Phase2 自动化验收脚本（校验章节、交互、验证调用与性能边界）。
  - 额外 demo/探索脚本：如 `convergent_sequence_explorer.py` 等，用于序列/柯西相关交互探索。
  - `requirements.txt`：Phase2 依赖锁定（包含 Plotly 3D 可视化相关约束）。
- `Phase3/`：第10-13章（高级分析工具）
  - `RealAnalysis_Phase3.ipynb`：主教学 Notebook。
  - `utils.py`：Phase3 工具库（新增傅里叶/Gamma/压缩映射验证与音频降级）。
  - `test_mvp_phase3.py`：Phase3 自动化验收脚本（含可选音频测试）。
  - `requirements.txt`：Phase3 依赖锁定。
- `Phase4/`：第14-16章（应用与综合）
  - `RealAnalysis_Phase4.ipynb`：主教学 Notebook（包含“系统元数据/性能护栏/扩展方向”等汇总内容）。
  - `utils.py`：Phase1 工具库的拷贝版。
  - `utils_v3.py`：Phase3 工具库的复用版（用于Phase 4扩展，接口与Phase 3保持兼容）。
- `Modeling-33/`：建模实验室生成器（独立产品线）
  - `generator.py`：生成 `mathematical_modeling_lab.ipynb` 的脚本，目标是生成“自包含 notebook 教学项目”。
  - `README.md`：建模实验室的使用与技术保障说明。
- 根目录
  - `requirements.txt`：基础依赖锁定（面向 Phase 基础能力）。
  - `test_mvp.py`：早期“单 Notebook + 单 utils”的遗留验收脚本（目前引用 `RealAnalysis.ipynb` 与根目录 `utils.py`，与 Phase 化结构不一致）。
  - `README.md` / `README.zh-CN.md`：项目概览与运行指引。

## 4. 课程内容组织方式（Phase → Chapter → Level）

### 4.1 Phase 划分

- Phase 1：第1-4章（完备性、连续性、微分学核心）
- Phase 2：第5-9章（积分、度量空间与相关主题）
- Phase 3：第10-13章（傅里叶级数、特殊函数、R-S 积分、压缩映射等）
- Phase 4：第14-16章（应用与综合，并包含系统总结与扩展规划）

### 4.2 Chapter 内部的 Level 结构

Notebook 以章节为单位，每章通常采用分层结构：

- Level 1：一键演示/可视化直觉（快速建立概念图像）
- Level 2：可调参数探索（滑块改变 ε、δ、分划数、谐波数等）
- Level 3：构造题/实现题 + `validate()` 即时验收（形成学习闭环）

这种结构通过“交互控件数量限制 + 验证调用次数指标”在自动化脚本中被间接检查。

## 5. 核心设计原则与工程约束（从代码与 Notebook 反向提炼）

项目在多个地方体现“教学 MVP 工程约束”，典型约束包括：

- 可启动性：学生侧以 Notebook 为中心，倾向“解压即用、Run All”。
- 版本稳定：依赖锁定到 minor（例如 `numpy>=1.24.0,<1.25`），降低环境漂移风险。
- 性能护栏：
  - 采样点上限（示例中常见约束为 ≤ 10^4）
  - 动画帧上限（≤ 30 帧）
  - 单元格运行时长目标（Phase 2/3 的脚本以 45 秒作为超时边界）
- 功能降级：可选增强（3D/音频）失败时不阻断核心教学流程（Phase3 的 SOUND_AVAILABLE 分支）。
- “学生无需阅读工具库”：工具库以稳定接口为主，Notebook 以导入与调用为主，降低认知负担。

## 6. 工具库（utils）体系：接口、版本与复用策略

项目的教学能力主要沉淀在 `utils.py`（不同 Phase 版本）中，形成“Notebook → utils → 底层数值/绘图/验证”的调用链。

### 6.1 共同基础接口（Phase 1-3 均存在变体）

1) 环境检测

- `check_environment()`：检查 numpy/matplotlib 等核心库是否可用，并输出可选能力状态。
  - Phase 1：同时做 matplotlib 中文字体自动选择（按字体优先级扫描系统字体）。
  - Phase 3：额外输出音频能力是否可用。

2) 统一绘图

- `plot_unified(func, x_range, title=..., highlight_point=...)`：
  - 以固定采样密度绘制函数曲线，并支持重点点位标注。
  - 通过 try/except 兼容函数向量化与逐点计算两种形态。

3) 探索型工具

- `dedekind_cut(alpha, show_explanation=False)`：生成有理数网格并可视化 Dedekind 分割（同时返回近似“是否有理数”的判断）。
- `find_delta(func, x0, epsilon, ...)`：通过迭代调整 delta 的方式探索 ε-δ 定义中的 δ 候选。
- `bolzano_weierstrass(sequence, ...)`：用核密度估计（`scipy.stats.gaussian_kde`）寻找聚点候选。
- `taylor_approximate(func, a, n, xs)`：通过有限差分/数值导数近似泰勒多项式（高阶时调用 `scipy.misc.derivative` 兜底）。

### 6.2 轻量验证框架：validate() 的形态与理念

`validate(student_obj, theorem_name, tol=...)` 是教学闭环的关键接口：

- 输入形态允许是函数（Callable）或字典（dict），以便覆盖“提交函数”与“提交结构化结果”两类作业。
- 内部通过 `test_cases` 映射把 `theorem_name` 路由到具体 `_test_*` 函数。
- 失败通过抛 `AssertionError` 给出即时、具体的反馈文本（面向学生）。

不同 Phase 的验证集合逐渐扩展：

- Phase 1：完备性/连续性/可导性/介值定理/罗尔定理/中值定理等。
- Phase 2：新增 `INTEGRABILITY_CONDITION`、`METRIC_SPACE_VALID` 等面向积分与度量空间的验证。
- Phase 3：新增 `FOURIER_SERIES_VALID`、`GAMMA_FUNCTION_VALID`、`CONTRACTION_FAIL_VALID` 等，用于傅里叶/特殊函数/压缩映射主题；并引入 `validate_special_func()` 等辅助。

### 6.3 多份 utils 并存的现状

仓库当前存在多份风格不同的工具库实现：

- `Phase1/utils.py`：带字体自动选择、Phase1 验证集。
- `Phase2/utils.py`：声明 Phase2 完全复用，并在 `validate()` 中扩展测试用例。
- `Phase3/utils.py`：Phase3 扩展（音频、特殊函数、更多验证器）。
- `Phase4/utils.py` 与 `Phase4/utils_v3.py`：分别是 Phase1 与 Phase3 工具库的拷贝。
- 根目录 `unitls.py`：早期 MVP 版本工具库（文件名疑似拼写错误，且接口更精简）。

这种结构体现了“阶段交付、就地复制、降低依赖耦合”的思路，但也带来一致性与维护成本（见第 10 节）。

## 7. 自动化验收脚本（test_mvp_phase*.py）：它们在验证什么

Phase 2 与 Phase 3 的验收脚本体现了项目的工程质量目标：用静态文本检查 + 运行时抽检，快速确认“可教/可用/可跑”。

### 7.1 Phase 2：test_mvp_phase2.py

典型检查维度：

- 运行时功能抽检：在受控超时内导入 utils 并执行关键计算（例如 Darboux 和）。
- 教学有效性检查（读 ipynb 文本）：
  - 章节存在性（第5-9章）
  - Level 分层（第5-6章需 Level 1/2/3；第7-9章倾向仅 Level 1）
  - `validate(` 调用次数（保证闭环存在）
  - Plotly 导入（确保 3D 可视化能力存在）
- 数学抽检：
  - 可积性/度量合法性验证是否能区分好坏提交
- 性能边界抽检：
  - 采样点数量估算 ≤ 10^4
  - 动画存在性提示（允许无动画）

### 7.2 Phase 3：test_mvp_phase3.py

在 Phase 2 基础上增加：

- 傅里叶系数验证、Gamma 验证、非压缩映射识别等数学抽检。
- 可选音频测试（sounddevice 存在则播放/生成，不存在则验证降级逻辑）。
- 统计汇总（章节数、widgets.interact 数量、validate 调用数量、Notebook 行数等）。

### 7.3 Phase 1 / 根目录脚本的现状

- `Phase1/test_mvp_phase1.py` 当前为占位，不具备验收能力。
- 根目录 `test_mvp.py` 仍面向早期“RealAnalysis.ipynb + 根目录 utils.py”的结构，和当前 Phase 化结构不一致，因此更像遗留参考实现。

## 8. Modeling-33：建模实验室生成器（独立子系统）

`Modeling-33/generator.py` 的目标不是“运行一个库”，而是“生成一个可直接教学的自包含 Notebook”。它把大量逻辑以内嵌字符串形式写进 notebook cell，实现以下能力：

### 8.1 首 Cell：环境验证 + 自动安装 + 导入容错

- 强制 Python 版本检查（目标为 3.11）。
- 声明 REQUIRED_PACKAGES 并逐个尝试 import，不存在则调用 pip 安装。
- 生成 `environment_check.log`（日志）与 `import_test_results.json`（导入测试结果）。

### 8.2 章节内容：可折叠 Markdown + 实验类 + 独立测试块

每章通常包含：

- Markdown 章节内容（含内嵌 HTML/JS 折叠按钮，用于课堂展示）。
- Code cell：定义一个实验类（如拟合、插值、ODE、优化、图算法等），并提供 `interactive_*()` 用 ipywidgets 交互演示。
- “独立测试块”：`if __name__ == "__main__":` 的轻量自检，强调可单章运行/验收。

### 8.3 集中式验证：VALIDATION_DICT + validate_all()

- 在 notebook 内部定义 `VALIDATION_DICT`，把“输入/期望/来源（PDF 原文引用）”集中管理。
- `validate_all()` 依次运行关键示例，输出通过/失败并生成 `validation_report.json`。

### 8.4 教学反馈：测验 + 进度条 + 非侵入式提示

通过 ipywidgets 组合 RadioButtons、进度条等：

- 每章若干选择题，答题正确进度 +20%。
- 错误提示用 `threading.Timer` 延时清除，避免持续干扰。
- 最终写入 `progress_state.json`。

### 8.5 可视化创意单元

例如误差雷达图（Plotly），用于对比不同方法在不同噪声级别下的误差表现，强化“方法选择”的直观理解。

## 9. 依赖与版本策略（可复现性优先）

依赖文件体现“教学稳定性优先”的策略：

- 根目录 `requirements.txt`：基础交互教学最小集合（numpy/matplotlib/ipywidgets/jupyter/scipy + 可选 numba）。
- Phase1/Phase2/Phase3 各自维护 requirements：
  - Phase2/Phase3 引入 plotly（3D）。
  - Phase3 引入 sounddevice（可选）。
- 版本范围普遍锁定到 minor（`<x.y+1`），降低上游 breaking changes 风险。

## 10. 已知不一致/技术债（文档化记录）

以下问题来自对当前代码与脚本的直接阅读，建议作为后续维护清单：

1) 根目录遗留脚本与现结构不一致

- `test_mvp.py` 读取 `RealAnalysis.ipynb` 且 `import utils`（根目录），与 Phase 化结构不匹配。
- 根目录工具库文件名为 `unitls.py`（疑似拼写错误），并非 `utils.py`。

3) Phase 依赖声明与实际使用存在偏差的风险

4) 命名一致性

## 11. 扩展点与演进建议（面向未来迭代）

### 11.1 教学内容扩展

- 新增章节时建议复用既有模板：每章保持 Level 1/2/3 结构，且 Level 3 必须落到 `validate()` 闭环。
- Phase 4 notebook 已给出扩展方向：复分析、泛函分析、微分几何等（可沿用交互 + 验证范式）。

### 11.2 验证体系扩展（优先级高）

- 为新定理添加验证项：在对应 Phase 的 `validate()` `test_cases` 中增加 key，并实现 `_test_*`。
- 验证策略建议保持“少量高价值用例 + 清晰错误信息”，避免过度形式化导致学生体验下降。

### 11.3 工具库统一（中期）

如需降低维护成本，可考虑将 Phase1/2/3 的 utils 收敛为单一模块，并通过“能力开关/可选依赖探测”启用不同功能；Phase 目前的复制策略更偏“交付导向”，统一属于后期优化工作。

### 11.4 自动化脚本补齐（短期）

- 补齐 Phase1 的验收脚本或迁移根目录遗留脚本，使 README 中的命令可真实执行。
