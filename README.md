# Paper Reading Skill

[English](README_EN.md) · [MIT License](LICENSE) · [更新日志](CHANGELOG.md)

一个面向科研学习的 Agent Skill，让 AI 不只总结论文，而是讲清楚研究问题、模型数据流、公式、图表、消融实验与创新价值，并将阅读结果转化为组会汇报和理解检验。

尤其适合计算机视觉、深度学习、无人机视觉感知、目标检测及小目标检测；也可按论文结构扩展到其他方向。

## 快速安装

**DeepSeek Harness（DSH）插件版 v1.2.0：** 在「插件 → 添加插件」中输入 `https://github.com/Vcolor7/paper-reading-skill`（或 `github:Vcolor7/paper-reading-skill`）。详见 [DSH 安装教程](docs/DSH.md)。此适配已实现，真实客户端安装仍待验证；普通 DeepSeek 网页版请使用下方通用版。


**普通 AI 聊天平台（DeepSeek、Kimi、豆包、通义千问等）：** [下载通用单文件版 Markdown](https://github.com/Vcolor7/paper-reading-skill/raw/refs/heads/main/downloads/paper-reading-universal.md)，与论文 PDF 一起上传，或粘贴指令文本。五份参考文档已内置，不必解压 ZIP 或逐个上传。此方式不是原生 Skill 安装；各平台实际导入与 PDF 图表理解能力尚未逐一测试。


[![Download Skill ZIP](https://img.shields.io/badge/下载-Skill%20ZIP-blue)](https://github.com/Vcolor7/paper-reading-skill/raw/refs/heads/main/downloads/paper-reading.zip) · [完整安装指南](docs/INSTALL.md) · [兼容性测试](docs/COMPATIBILITY.md)

**网页端：** 下载上方 `paper-reading.zip`，无需解压或重新打包；在支持自定义 Skills 的 Claude 或 ChatGPT 中使用上传入口（账号需具备此功能）。

**本地 IDE / CLI：** 克隆仓库后，在你要安装 Skill 的项目目录运行：

```bash
git clone https://github.com/Vcolor7/paper-reading-skill.git
python paper-reading-skill/scripts/install.py --agent codex
```

将 `codex` 替换为 `claude` 或 `cursor` 可安装到对应项目目录。Windows 可用 `py -3` 代替 `python`。脚本需要 Python 3.9+，只复制本地文件，不需要管理员权限或联网；Skill 本身不依赖 Python。默认不会覆盖已有 Skill。

安装后上传论文，输入：**使用 paper-reading Skill 精读这篇论文，一次性讲完。**

## 核心流程

```mermaid
flowchart TD
    A[论文定位与研究动机] --> B[整体框架与数据流]
    B --> C[逐模块、逐公式、逐图]
    C --> D[对比实验与消融]
    D --> E[创新价值与局限]
    E --> F[组会讲稿与理解检验]
    E -. 按需 .-> G[代码复现规划]
```

| 模式 | 输出 |
|---|---|
| 精读 | 一次完整讲解，覆盖主要章节、图表、公式及关键实验 |
| 略读 | 问题、思路、框架、证据及是否值得精读 |
| 局部精讲 | 按真实图、表、公式编号解释输入输出与机制 |
| 组会汇报 | 开场、PPT 结构、逐图讲稿及修改建议 |
| 理解检验 | 由浅入深的问题，按需解析 |
| 复现衔接 | 官方代码定位、环境、数据、训练与评估计划 |

## 使用方法

这是基于 [Agent Skills 开放规范](https://agentskills.io/specification) 的 Markdown 指令包，不是独立运行的软件或论文数据库，无需安装 Python 依赖。

**支持 Agent Skills 的工具：** 下载或克隆本仓库，将整个 `paper-reading/` 目录（包括 `references/`）放入该工具文档指定的技能目录或使用其导入方式。不同工具的安装路径和触发机制可能不同。启用技能后，提供论文 PDF、文本或可访问链接并提出阅读要求。

**普通 AI 聊天：** 上传 `SKILL.md` 与相关参考文件（或复制内容），同时提供论文，并要求按照该技能执行。此方式不保证自动发现技能，也不保证平台能够读取所有参考文件。

示例指令：

```text
按照 paper-reading Skill 精读这篇论文，一次性讲完。
先解释研究动机和整体网络，再逐图逐模块分析公式与实验，
最后给我一段组会开场和理解检验题。
```

更多示例：[精读](examples/deep-reading.md)、[略读](examples/quick-reading.md)、[组会](examples/presentation.md)、[复现](examples/reproduction.md)。

## 仓库结构

```text
paper-reading-skill/
├── README.md
├── README_EN.md
├── LICENSE
├── CHANGELOG.md
├── .gitignore
├── package.json    # DSH 插件入口
├── cordis.patch.yml
├── index.js
├── locale/
├── icon.svg
├── downloads/      # 可直接导入的 ZIP
├── docs/           # 安装指南与兼容性检查
├── scripts/        # 安装、检查与打包脚本
├── paper-reading/
│   ├── SKILL.md
│   └── references/
│       ├── reading-workflow.md
│       ├── figure-guide.md
│       ├── experiment-guide.md
│       ├── presentation-guide.md
│       └── reproduction-guide.md
└── examples/
    ├── deep-reading.md
    ├── quick-reading.md
    ├── presentation.md
    └── reproduction.md
```

## 可靠性与边界

以论文原文为依据，保留真实图表编号；将论文事实、推断与建议区分开；不编造实验数据或首创性。能否读取 PDF 页面、检索论文、访问代码与执行实验取决于宿主工具。AI 输出仍需研究者核验，尤其是公式、指标和复现结论。本仓库提供格式检查与人工验收清单，但不保证所有客户端均已通过运行验证。本仓库未包含第三方论文 PDF、图片、模型权重或数据集，也不声称已在所有支持 Skills 的工具中完成实测。

## 贡献与许可

欢迎提交 Issue 或 Pull Request，提出新的阅读模板、术语解释或可靠性改进。请勿提交未经授权的论文全文、个人资料或访问密钥。

本仓库原创指令与示例按 [MIT License](LICENSE) 发布；第三方论文及代码遵循各自的许可。
