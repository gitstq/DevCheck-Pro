<div align="center">

# 🔍 DevCheck Pro

**AI Coding Agent Environment Diagnostic & Optimization Engine**

**轻量级AI编码代理环境智能诊断与优化引擎**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-orange)](.)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20macOS%20%7C%20Windows-lightgrey)](.)

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

</div>

---

## English

### 🎉 Introduction

**DevCheck Pro** is a comprehensive CLI tool designed to diagnose and optimize development environments for AI coding agents like **Claude Code**, **Codex CLI**, **Gemini CLI**, **Aider**, and more.

With the rise of AI-powered coding assistants, ensuring your environment is properly configured becomes crucial. DevCheck Pro automatically scans your system, identifies potential issues, and provides actionable recommendations to optimize your setup for AI-assisted development.

### ✨ Key Features

- 🔍 **Comprehensive Environment Scan** - Detects Python, Git, system resources, and development tools
- 🤖 **AI Agent Detection** - Identifies installed AI coding tools (Claude Code, Codex, Gemini, etc.)
- 📊 **Health Scoring** - Provides an overall environment score with detailed breakdown
- 💡 **Smart Recommendations** - Offers specific fixes for detected issues
- 📈 **Multiple Report Formats** - Export results as JSON or text reports
- 🎯 **Zero Dependencies** - Pure Python implementation, no external packages required
- 🖥️ **Cross-Platform** - Works on Linux, macOS, and Windows

### 🚀 Quick Start

#### Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/DevCheck-Pro.git
cd DevCheck-Pro

# Run directly
python devcheck_pro.py

# Or install globally
pip install -e .
devcheck-pro
```

#### Usage

```bash
# Run all checks
python devcheck_pro.py

# Export results to JSON
python devcheck_pro.py --json report.json

# Save text report
python devcheck_pro.py --report report.txt

# Show version
python devcheck_pro.py --version
```

### 📖 Detailed Usage

#### Environment Checks Included

| Category | Checks |
|----------|--------|
| **Python** | Version, pip, venv module |
| **AI Tools** | Claude Code, Codex CLI, Gemini CLI, Aider, Ollama, etc. |
| **Git** | Installation, user config, global .gitignore |
| **Resources** | Memory, disk space |
| **Dev Tools** | Node.js, npm, Docker, VS Code, curl, wget, jq |
| **Environment** | API keys, PATH, shell config |

#### Sample Output

```
╔══════════════════════════════════════════════════════════════════╗
║   🔍 DevCheck Pro - AI Coding Agent Environment Diagnostic      ║
╚══════════════════════════════════════════════════════════════════╝

📋 System Information:
   OS: Linux 5.15.0 (x86_64)
   Python: 3.10.12
   Shell: /bin/bash

🔧 Running Environment Checks...

📈 ENVIRONMENT SCORE

  ████████████████████████████████████████
  Score: 85/100 - Good

  ✓ Pass: 24
  ⚠ Warning: 3
  ✗ Fail: 0
  ℹ Info: 5
```

### 💡 Design Philosophy

DevCheck Pro was built with the following principles:

1. **Simplicity** - Zero dependencies, single-file operation
2. **Comprehensiveness** - Covers all aspects of AI agent environment setup
3. **Actionability** - Every warning includes specific fix instructions
4. **Extensibility** - Easy to add new checks and categories

### 📦 Packaging & Distribution

```bash
# Build distribution packages
python -m build

# Install from source
pip install .

# Run after installation
devcheck-pro
```

### 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) for details.

---

## 简体中文

### 🎉 项目介绍

**DevCheck Pro** 是一款专为 AI 编码代理（如 **Claude Code**、**Codex CLI**、**Gemini CLI**、**Aider** 等）设计的综合环境诊断与优化 CLI 工具。

随着 AI 编程助手的兴起，确保开发环境配置正确变得至关重要。DevCheck Pro 自动扫描系统、识别潜在问题，并提供可操作的优化建议。

### ✨ 核心特性

- 🔍 **全面环境扫描** - 检测 Python、Git、系统资源和开发工具
- 🤖 **AI 代理检测** - 识别已安装的 AI 编码工具
- 📊 **健康评分** - 提供整体环境评分和详细分析
- 💡 **智能建议** - 为检测到的问题提供具体修复方案
- 📈 **多格式报告** - 支持 JSON 和文本报告导出
- 🎯 **零依赖** - 纯 Python 实现，无需外部包
- 🖥️ **跨平台** - 支持 Linux、macOS 和 Windows

### 🚀 快速开始

#### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/DevCheck-Pro.git
cd DevCheck-Pro

# 直接运行
python devcheck_pro.py

# 或全局安装
pip install -e .
devcheck-pro
```

#### 使用

```bash
# 运行所有检查
python devcheck_pro.py

# 导出 JSON 报告
python devcheck_pro.py --json report.json

# 保存文本报告
python devcheck_pro.py --report report.txt

# 显示版本
python devcheck_pro.py --version
```

### 📖 详细使用指南

#### 包含的环境检查

| 类别 | 检查项 |
|------|--------|
| **Python** | 版本、pip、venv 模块 |
| **AI 工具** | Claude Code、Codex CLI、Gemini CLI、Aider、Ollama 等 |
| **Git** | 安装、用户配置、全局 .gitignore |
| **资源** | 内存、磁盘空间 |
| **开发工具** | Node.js、npm、Docker、VS Code、curl、wget、jq |
| **环境变量** | API 密钥、PATH、shell 配置 |

### 💡 设计理念

DevCheck Pro 遵循以下设计原则：

1. **简洁性** - 零依赖，单文件运行
2. **全面性** - 覆盖 AI 代理环境设置的所有方面
3. **可操作性** - 每个警告都包含具体的修复说明
4. **可扩展性** - 易于添加新的检查项和类别

### 📦 打包与部署

```bash
# 构建分发包
python -m build

# 从源码安装
pip install .

# 安装后运行
devcheck-pro
```

### 🤝 贡献指南

欢迎贡献！请参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 了解指南。

### 📄 开源协议

本项目采用 MIT 协议 - 详见 [LICENSE](LICENSE)。

---

## 繁體中文

### 🎉 專案介紹

**DevCheck Pro** 是一款專為 AI 編碼代理（如 **Claude Code**、**Codex CLI**、**Gemini CLI**、**Aider** 等）設計的綜合環境診斷與優化 CLI 工具。

隨著 AI 編程助手的興起，確保開發環境配置正確變得至關重要。DevCheck Pro 自動掃描系統、識別潛在問題，並提供可操作的優化建議。

### ✨ 核心特性

- 🔍 **全面環境掃描** - 檢測 Python、Git、系統資源和開發工具
- 🤖 **AI 代理檢測** - 識別已安裝的 AI 編碼工具
- 📊 **健康評分** - 提供整體環境評分和詳細分析
- 💡 **智能建議** - 為檢測到的問題提供具體修復方案
- 📈 **多格式報告** - 支援 JSON 和文本報告導出
- 🎯 **零依賴** - 純 Python 實現，無需外部套件
- 🖥️ **跨平台** - 支援 Linux、macOS 和 Windows

### 🚀 快速開始

#### 安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/DevCheck-Pro.git
cd DevCheck-Pro

# 直接運行
python devcheck_pro.py

# 或全局安裝
pip install -e .
devcheck-pro
```

#### 使用

```bash
# 運行所有檢查
python devcheck_pro.py

# 導出 JSON 報告
python devcheck_pro.py --json report.json

# 保存文本報告
python devcheck_pro.py --report report.txt

# 顯示版本
python devcheck_pro.py --version
```

### 📖 詳細使用指南

#### 包含的環境檢查

| 類別 | 檢查項 |
|------|--------|
| **Python** | 版本、pip、venv 模組 |
| **AI 工具** | Claude Code、Codex CLI、Gemini CLI、Aider、Ollama 等 |
| **Git** | 安裝、用戶配置、全域 .gitignore |
| **資源** | 記憶體、磁碟空間 |
| **開發工具** | Node.js、npm、Docker、VS Code、curl、wget、jq |
| **環境變數** | API 金鑰、PATH、shell 配置 |

### 💡 設計理念

DevCheck Pro 遵循以下設計原則：

1. **簡潔性** - 零依賴，單檔案運行
2. **全面性** - 覆蓋 AI 代理環境設置的所有方面
3. **可操作性** - 每個警告都包含具體的修復說明
4. **可擴展性** - 易於添加新的檢查項和類別

### 📦 打包與部署

```bash
# 構建分發包
python -m build

# 從源碼安裝
pip install .

# 安裝後運行
devcheck-pro
```

### 🤝 貢獻指南

歡迎貢獻！請參閱 [CONTRIBUTING.md](CONTRIBUTING.md) 了解指南。

### 📄 開源協議

本專案採用 MIT 協議 - 詳見 [LICENSE](LICENSE)。

---

<div align="center">

**Made with ❤️ for the AI coding community**

[Report Issue](https://github.com/gitstq/DevCheck-Pro/issues) | [Contribute](https://github.com/gitstq/DevCheck-Pro/pulls)

</div>
