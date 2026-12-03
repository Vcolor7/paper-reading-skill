# Paper Reading Skill · 论文精读

**v1.0.0**

[![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Validate and package skill](https://github.com/Vcolor7/paper-reading-skill/actions/workflows/skill.yml/badge.svg)](https://github.com/Vcolor7/paper-reading-skill/actions/workflows/skill.yml)

面向 ChatGPT 与 DeepSeek 的论文阅读技能，专注于计算机视觉、深度学习、无人机视觉感知和小目标检测，也适用于其他科研方向。帮助读者从研究动机、模型结构和实验证据出发理解论文，并形成组会讲稿与研究启发。

## 安装与使用

| 你使用的客户端 | 安装或使用方式 |
|---|---|
| ChatGPT，有 Skills 上传入口 | [下载 Skill ZIP](https://github.com/Vcolor7/paper-reading-skill/raw/refs/heads/main/downloads/paper-reading.zip)，打开「插件 → Skills → Add → Upload from your computer」并上传。[官方说明](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| DeepSeek Harness 桌面端 | 打开「插件 → 添加插件」，粘贴下方安装地址，安装并启用「论文精读」。[备用地址和本地安装](docs/DSH.md) |
| 普通 DeepSeek 对话，或没有 Skills 上传入口的 ChatGPT | [下载通用 Markdown](https://github.com/Vcolor7/paper-reading-skill/raw/refs/heads/main/downloads/paper-reading-universal.md)，与论文 PDF 一起上传，或将 Markdown 内容粘贴到对话。 |

**DeepSeek Harness 安装地址**

```text
https://cdn.jsdelivr.net/gh/Vcolor7/paper-reading-skill@main/downloads/dsh-plugin-paper-reading-1.0.0.tgz
```

### 开始阅读

> [!TIP]
> **全文精读推荐优先使用 ChatGPT。** 从目前的使用体验看，ChatGPT 上的精读效果较好，**DeepSeek 上的精读效果相对欠佳**。
>
> **精读一次性讲完整篇论文**，也可指定略读、某张图或某个公式。需要**组会讲稿、自测题或复现计划**时，在提问中说明即可。

上传论文后，发送：

```text
使用 paper-reading 精读这篇论文，一次性讲完。
```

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
  dsh-plugin-paper-reading-1.0.0.tgz # DeepSeek Harness 安装包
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
npm pack --pack-destination downloads
```

GitHub Actions 检查两个安装包、通用版与源码的一致性，并测试 DeepSeek 插件注册。

[更新日志](CHANGELOG.md) · [MIT 开源协议](LICENSE) · 作者：Vcolor7
