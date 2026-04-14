
## **执行与使用指南**

### **第1步：生成Notebook**
```bash
python ./Modeling-33/generator.py
```

### **第2步：启动环境**
```bash
# 确保Python 3.11
conda activate RAnaly-2512k

# 安装Jupyter
pip install jupyter
```

### **第3步：运行Notebook**
```bash
jupyter notebook mathematical_modeling_lab.ipynb
```

### **第4步：执行流程**
1. **第一个Cell**：自动安装依赖并检查环境
2. **依次执行**：每个章节可独立运行`if __name__ == "__main__"`测试
3. **交互控件**：调整滑块、按钮等查看实时效果
4. **完成测验**：每章测验答对后进度+20%
5. **运行验证**：执行`validate_all()`查看PDF匹配度
6. **最终测试**：运行最后一个cell显示`✅ RAnaly-kimi2 Phase 2 Ready`

---

## **技术实现保障**

| 要求项 | 实现方式 | 验证方法 |
|--------|----------|----------|
| **Python 3.11** | `sys.version_info[:2] != (3, 11)`时抛出`RuntimeError` | 运行首cell |
| **依赖版本** | `numpy>=1.24.0,<1.25`等精确范围 | `pip list`查看 |
| **导入容错** | 所有import包裹`try/except` + `%pip install` | 自动生成`import_test_results.json` |
| **章节折叠** | JavaScript内嵌HTML按钮，无需插件 | 点击按钮测试 |
| **独立测试** | 每章末尾`if __name__ == "__main__":` | 单独执行章节cell |
| **PDF验证** | `VALIDATION_DICT` + `SequenceMatcher` | 运行`validate_all()` |
| **交互控件** | `FloatLogSlider`, `Play`, `ToggleButtons`等 | 调整参数看实时更新 |
| **非侵入反馈** | `threading.Timer(5.0, clear_output)` | 答错后5秒自动清除 |
| **误差雷达图** | Plotly `Scatterpolar` + PDF公式`hovertemplate` | 悬停查看公式片段 |
| **进度追踪** | 全局`_progress`变量 + `IntProgress` | 完成测验后自动+20% |

---

## **验收标准自测**
执行最终cell将自动验证：
```python
assert sys.version_info[:2] == (3, 11)
assert validate_all().passed == len(VALIDATION_DICT)
assert not any('ERROR' in cell.outputs for cell in nb.cells)
print("✅ RAnaly-kimi2 Phase 2 Ready")
```
