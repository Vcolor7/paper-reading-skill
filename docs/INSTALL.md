# 安装指南 / Installation guide

[返回首页 / Home](../README.md) · [Download paper-reading.zip](https://github.com/Vcolor7/paper-reading-skill/raw/refs/heads/main/downloads/paper-reading.zip)

## 0. DeepSeek Harness (DSH)

在插件安装框输入 `https://github.com/Vcolor7/paper-reading-skill` 或 `github:Vcolor7/paper-reading-skill`。插件版 1.2.0，无额外依赖；真实 DSH 安装尚未验证。详见 [DSH 专用指南](DSH.md)。项目级原生 Skill 也可复制到 `.dsh/skills/paper-reading/`。

Use the DSH plugin installer or copy the native skill into `.dsh/skills/paper-reading/`. See the [DSH guide](DSH.md).

## 1. Claude 网页端 / Claude web

1. 下载 `paper-reading.zip`，不要解压。
2. 在支持自定义 Skills 的账号中打开 Customize → Skills（界面可能因版本或组织设置不同）。
3. 选择上传技能，选择 ZIP，并启用该技能。
4. 上传合法获取的论文 PDF，要求使用 paper-reading 精读。

Download the ZIP, upload it through the custom Skills UI, enable the skill, and attach a paper.
[官方文档 / Official documentation](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## 2. ChatGPT

在有 Skills 功能的账号中打开 Skills → Add → Upload from your computer，按界面提示上传 ZIP。若界面不支持这种 ZIP 或没有 Skills 入口，不代表仓库格式有误；请参考官方帮助或使用下面的普通聊天方式。上传内容可能需要通过平台扫描或组织审核。

If Skills and the upload option are available, use them to import the archive. Otherwise use the ordinary-chat fallback below.
[官方帮助 / Official help](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

## 3. 本地 IDE / CLI（Codex、Claude Code、Cursor）

从目标项目根目录运行，先克隆本仓库：

```bash
git clone https://github.com/Vcolor7/paper-reading-skill.git
python paper-reading-skill/scripts/install.py --agent codex
```

可选 `--agent claude` 或 `--agent cursor`；Windows 也可用 `py -3`。如果仓库已下载，直接指定其中的脚本路径即可。脚本默认安装到当前目录，也支持 `--project /path/to/project`。不自动覆盖现有文件；更新时先备份并移走旧技能目录，再运行安装。

Run the script from the target project's root (or pass --project). It requires Python 3.9+, uses only the standard library, and never silently overwrites a skill.

| Agent | Project path / 项目安装目录 | Official docs |
|---|---|---|
| Codex | `.agents/skills/paper-reading/` | [Skills](https://developers.openai.com/codex/skills) |
| Claude Code | `.claude/skills/paper-reading/` | [Skills](https://code.claude.com/docs/en/skills) |
| Cursor | `.cursor/skills/paper-reading/` | [Skills](https://cursor.com/docs/skills) |

手动安装无需 Python：将仓库中的整个 `paper-reading/` 文件夹复制到上表对应父目录（不要形成重复嵌套）。安装后重新打开项目或启动新的会话；根据软件支持的方式显式调用或描述任务，确认技能被发现。

Manual installation: copy the entire skill folder to the appropriate parent path, then reopen the project or start a new session and explicitly request the skill.

## 4. 普通 AI 聊天 / Ordinary AI chat

**普通 AI 聊天平台（DeepSeek、Kimi、豆包、通义千问等）：** [下载通用单文件版 Markdown](https://github.com/Vcolor7/paper-reading-skill/raw/refs/heads/main/downloads/paper-reading-universal.md)，与论文 PDF 一起上传，或粘贴指令文本。五份参考文档已内置，不必解压 ZIP 或逐个上传。此方式不是原生 Skill 安装；各平台实际导入与 PDF 图表理解能力尚未逐一测试。

**Ordinary AI chats (DeepSeek, Kimi, Doubao, Qwen, etc.):** [download the standalone Markdown edition](https://github.com/Vcolor7/paper-reading-skill/raw/refs/heads/main/downloads/paper-reading-universal.md), attach it with the paper or paste its contents. All five reference guides are embedded. This is prompt-based use, not native Skill installation; client behavior has not been individually tested.


没有原生 Skills 功能时，可上传 `SKILL.md`、`references/` 内相关 Markdown 文档以及论文，要求 AI 严格依照指令阅读。不能读取附件的工具可粘贴相关文字。此方式不是原生安装，也不保证自动触发。

Attach or paste the instructions and relevant references with your paper. This is not native skill discovery.

## 5. 验证 / Verify

提问：“你是否能发现 paper-reading Skill？请使用它精读我上传的论文，并根据原文讲解 Fig. 1。”核对真实图表编号、输入输出与证据；参考 [兼容性验收](COMPATIBILITY.md)。

The archive contains a single top-level paper-reading directory, including SKILL.md, LICENSE and references. No scripts run on import. Host access to papers, tools and custom skills varies. No client is claimed to have passed an actual runtime test yet.
