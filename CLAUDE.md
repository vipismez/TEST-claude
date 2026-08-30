# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概览

一个用于练习 Claude Code 的 Python 测试项目（由 C 版本改造而来）。当前只是一个 hello-world 级别的小程序，没有第三方依赖。

## 运行

```bash
python3 main.py   # 入口程序
python3 demo.py   # IDE 联动演示脚本
```

没有测试框架、linter 或构建系统，因此无需额外的构建/测试步骤。

## 结构约定

- `main.py` 是唯一入口。README 约定：后续功能直接加到 `main.py`，或用 Claude Code 扩展。
- `requirements.txt` 目前为空，新增依赖时在此记录并通过 `pip install -r requirements.txt` 安装。
- 代码注释与文档使用中文，与 README 保持一致。
- 本目录是 git 仓库（2026-08-30 `git init`，已推送 GitHub，分支改名 `main`）。`.gitignore` 已忽略 `__pycache__/`、`*.pyc`、`.venv/`、`venv/`。