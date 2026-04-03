# kb-skills — LLM 驱动的知识库管理工具

一套 Claude Code Skills，基于 Karpathy 的 LLM Knowledge Base 模式，让你用 LLM 管理个人或企业知识库。

核心理念：**人只负责投喂原料和提问，LLM 负责知识的编译、索引、查询、回填和自检。**

## Features

- **raw/ → wiki/ 两层分离**，LLM 自动编译
- **索引文件替代 RAG**，轻量高效
- **查询结果回填**，知识越用越厚
- **六项健康检查**（断链、孤岛、溯源、一致性、覆盖度、空白发现）
- **支持 PDF/Excel/图片 OCR/Word 预处理**
- **Obsidian 友好**（双链、图谱视图）

## Prerequisites

- Python 3.10+
- 依赖包见 `scripts/requirements.txt`（PyMuPDF、openpyxl、pandas、pytesseract、python-docx、Pillow）
- 推荐使用 [Obsidian](https://obsidian.md) 查看和浏览知识库

## Installation

```bash
git clone git@github.com:ChuYinan2023/kb-skills.git
```

然后将 skills 路径添加到 Claude Code。两种方式：

**1. 项目级别** — 在你的项目中添加 `.claude/settings.json`：

```json
{
  "permissions": {
    "additionalDirectories": ["/path/to/kb-skills/skills"]
  }
}
```

**2. 用户级别** — 添加到 `~/.claude/settings.json`：

```json
{
  "permissions": {
    "additionalDirectories": ["/path/to/kb-skills/skills"]
  }
}
```

安装 Python 依赖：

```bash
pip install -r /path/to/kb-skills/scripts/requirements.txt
```

## Quick Start

1. **`/kb-init`** — 初始化知识库（生成目录结构、索引文件、本体定义）
2. 将文件放入 `raw/`
3. **`/kb-ingest`** — 预处理并登记文件（自动提取 PDF/Excel/Word/图片）
4. **`/kb-compile`** — 编译为 wiki 文章（LLM 阅读原料，生成结构化文章）
5. **`/kb-query "你的问题"`** — 查询知识库（生成结构化报告）
6. **`/kb-file`** — 回填有价值的结果到 wiki
7. **`/kb-lint`** — 定期健康检查
8. **`/kb-status`** — 查看仪表盘

## Skills Reference

| Skill | 说明 |
|-------|------|
| `/kb-init` | 初始化知识库目录结构、索引和本体定义 |
| `/kb-ingest` | 预处理 raw/ 中的新文件并登记到索引 |
| `/kb-compile` | 将已导入的原始资料编译为 wiki 文章 |
| `/kb-query` | 对知识库提问，生成结构化报告 |
| `/kb-file` | 将查询输出回填到 wiki 知识库 |
| `/kb-lint` | 对知识库进行六项健康检查 |
| `/kb-status` | 展示知识库整体状态仪表盘 |

## SessionStart Hook

`/kb-init` 初始化时可选配置 SessionStart hook。配置后，每次打开 Claude Code 会话时自动检测 `raw/` 中的新文件并提醒处理。

Hook 脚本位于 `hooks/check_raw.py`。

## Inspired by

本项目受 Andrej Karpathy 提出的 [LLM Knowledge Bases](https://karpathy.ai) 模式启发：用 LLM 替代传统 RAG 管道，将非结构化资料编译为结构化知识库，以索引文件实现高效检索。

## License

MIT
