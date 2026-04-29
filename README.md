# RAnaly-2512k2 Real Analysis Interactive Teaching Project

[English](README.md) | [简体中文](README.zh-CN.md)

This repository provides phase-based interactive notebooks, utility libraries, and automated checks for real analysis teaching and learning.

## Overview
- **Phase-based curriculum**: Phase 1-4 covers Chapters 1-16, progressing from fundamentals to applications.
- **Interactive visualization**: ipywidgets + Matplotlib, with Plotly 3D visualization in Phase 2.
- **Instant validation**: a lightweight `validate()` checker to close the teaching loop.
- **Optional enhancement**: Phase 3 supports audio generation (optional dependency: `sounddevice`).

## Project Structure
- `Phase1/`: Chapters 1-4 (notebook + `utils.py` + test script)
- `Phase2/`: Chapters 5-9 (notebook + 3D visualization + test script)
- `Phase3/`: Chapters 10-13 (notebook + optional audio)
- `Phase4/`: Chapters 14-16 (notebook)
- `Modeling-33/`: modeling lab generator and docs
- `requirements.txt`: pinned base dependencies

## Setup
### Recommended
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Phase-Specific Dependencies
```bash
# Phase 1
pip install -r Phase1/requirements.txt

# Phase 2
pip install -r Phase2/requirements.txt

# Phase 3
pip install -r Phase3/requirements.txt
```

Note: Phase 2 requirements are tuned for Python 3.12 compatibility; other phases typically work with Python 3.11/3.10.

## Quick Start
### Launch Notebooks
```bash
jupyter notebook Phase1/RealAnalysis_Phase1.ipynb
jupyter notebook Phase2/RealAnalysis_Phase2.ipynb
jupyter notebook Phase3/RealAnalysis_Phase3.ipynb
jupyter notebook Phase4/RealAnalysis_Phase4.ipynb
```

### Generate Modeling Lab (Modeling-33)
```bash
python Modeling-33/generator.py
jupyter notebook mathematical_modeling_lab.ipynb
```

### Environment Check
```bash
python -c "import Phase1.utils as u; u.check_environment()"
```

## Tests
```bash
# Repository-level
python test_mvp.py
python test_mvp.py --all  # includes Modeling-33 generator

# Phase 1
python Phase1/test_mvp_phase1.py

# Phase 2
python Phase2/test_mvp_phase2.py --all

# Phase 3
python Phase3/test_mvp_phase3.py --all
```

Tip: Use `python test_mvp.py --all` for a one-shot repo check, or run phase scripts individually.

## Notes
- **Chinese fonts**: notebooks default to `PingFang SC/Heiti TC/Microsoft YaHei`.
- **Audio**: Phase 3 `generate_audio()` uses `sounddevice` and degrades gracefully if unavailable.
- **Performance constraints**: widgets, sampling points, and animation frames are capped for real-time teaching.
