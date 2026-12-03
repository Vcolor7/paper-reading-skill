# Paper Reading Skill · 论文精读

**v1.0.0**

[![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Validate and package skill](https://github.com/Vcolor7/paper-reading-skill/actions/workflows/skill.yml/badge.svg)](https://github.com/Vcolor7/paper-reading-skill/actions/workflows/skill.yml)

面向 ChatGPT 与 DeepSeek 的论文阅读技能，专注于计算机视觉、深度学习、无人机视觉感知和小目标检测，也适用于其他科研方向。帮助读者从研究动机、模型结构和实验证据出发理解论文，并形成组会讲稿与研究启发。

## 安装与使用

### ChatGPT

[下载 Skill ZIP](https://github.com/Vcolor7/paper-reading-skill/raw/refs/heads/main/downloads/paper-reading.zip)

打开 ChatGPT 的「插件（Plugins）→ Skills → Add → Upload from your computer」，上传 ZIP。此入口需要账号和工作区开通 Skills 功能；如果没有该入口，使用下方的单文件版即可。[官方说明](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### DeepSeek Harness

打开客户端的「插件 → 添加插件」，输入：

```text
https://github.com/Vcolor7/paper-reading-skill
```

点击安装并启用「论文精读」。如果需要本地安装，将仓库克隆或下载解压后，在添加插件中选择仓库根目录。[详细安装说明](docs/DSH.md)

### ChatGPT / DeepSeek 通用版

[下载通用 Markdown](https://github.com/Vcolor7/paper-reading-skill/raw/refs/heads/main/downloads/paper-reading-universal.md)

将 Markdown 和论文 PDF 一起上传，或复制 Markdown 内容到对话。无需安装插件，五份参考指南均已包含。

### 开始阅读

上传论文后，发送：

```text
使用 paper-reading 精读这篇论文，一次性讲完。
```

也可指定略读、某张图、某个公式、组会讲稿或复现计划。

## 核心功能

| 功能 | 内容 |
|---|---|
| 论文精读 | 研究动机、相关工作、整体架构、数据流与核心模块 |
| 图表与公式 | 按原文编号讲解图、表、公式和对应机制 |
| 实验分析 | 对比实验、消融实验、效率、创新性与局限 |
| 组会汇报 | 开场稿、PPT 结构、逐图讲稿与理解检验 |
| 快速阅读 | 提炼研究问题、核心思路和关键证据 |
| 复现规划 | 官方代码、环境、数据、训练和评估路线 |

以论文原文为依据，区分论文事实与推断，不编造公式或实验结果。对于客户端无法读取的图表，提供原图或截图后再分析。

## 项目结构

```text
paper-reading/
  SKILL.md                  # 核心阅读指令
  references/               # 五份详细指南
downloads/
  paper-reading.zip         # ChatGPT Skill 安装包
  paper-reading-universal.md # GPT / DeepSeek 通用版
docs/DSH.md                 # DeepSeek Harness 安装指南
scripts/                    # 构建及检查
package.json                # DSH 插件配置
cordis.patch.yml            # DSH 注册配置
index.js                    # DSH 插件入口
```

## 维护

修改核心指令或参考指南后，运行：

```bash
python scripts/package.py
python scripts/universal.py
```

GitHub Actions 检查安装包、通用版与源码的一致性，以及 DSH 插件注册接口和打包文件。

[更新日志](CHANGELOG.md) · [MIT 开源协议](LICENSE) · 作者：Vcolor7
