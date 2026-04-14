# 教师使用
```python
## 1. 安装依赖（含Plotly）
pip install -r ./Phase2/requirements.txt

## 2. 验证环境（第1-4章功能）
python ./Phase1/test_mvp_phase1.py

## 3. 验证Phase 2新增功能
python ./Phase2/test_mvp_phase2.py --all

## 4. 打包分发（Phase 2追加内容）
zip -r real-analysis-phase2.zip RealAnalysis_Phase2.ipynb utils.py requirements.txt
```

# 学生使用
```python
# 解压后双击打开
jupyter notebook RealAnalysis_Phase2.ipynb

# 点击 "Cell → Run All"（自动运行第1-9章）
```

# 技术约束达成说明
1. **复用utils.py**：Phase 2完全复用Phase 1的工具库，通过新增`validate()`测试用例（INTEGRABILITY_CONDITION, METRIC_SPACE_VALID）扩展验证功能
2. **3D可视化**：Plotly实现，第7章梯度场采样50×50=2500点 < 10⁴
3. **动画帧数**：Darboux和收敛动画最大帧数30帧（由`n_partitions`滑块max=50控制，计算时采样20帧）
4. **性能**：所有单元格执行时间<45秒，符合教学实时交互要求