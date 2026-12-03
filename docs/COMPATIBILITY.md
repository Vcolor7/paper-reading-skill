# 兼容性与验收 / Compatibility and acceptance

| 环境 / Client | 安装方式 / Method | 实机验证 / Runtime |
|---|---|---|
| DeepSeek Harness | GitHub bundle / .dsh/skills/ | 实机未测试 / Live untested |
| Claude web | ZIP upload | 未测试 / Not tested |
| ChatGPT (Skills enabled) | Upload via Skills UI | 未测试 / Not tested |
| Claude Code | .claude/skills/ | 未测试 / Not tested |
| Codex | .agents/skills/ | 未测试 / Not tested |
| Cursor | .cursor/skills/ | 未测试 / Not tested |

普通聊天平台（DeepSeek、Kimi、豆包、通义千问等）另有 [通用单文件版](../downloads/paper-reading-universal.md)，可通过附件或文本提示使用；并非原生 Skills 兼容性声明，尚未实机验证。

以上是基于官方文档的目标安装方式，不是实测结果。

## Automated checks / 自动检查

```bash
python scripts/package.py --check
```

检查当前仓库约定的 YAML 元数据、目录名、描述长度、参考文件链接、ZIP 安全路径、CRC 与源码一致性。此检查不是通用 Agent Skills 官方验证器，也不代表模型质量或客户端兼容性。重新生成包：`python scripts/package.py`。

DSH bundle mock-provider test: `node --test scripts/dsh.test.mjs`. This checks the registration contract against a test double, not a running DSH client. `npm pack --dry-run --json` checks packaging without installing dependencies.

## Manual acceptance / 人工验收

使用合法获得、含公式、结构图与实验表的论文。记录客户端版本、模型、论文名称、测试日期及实际结果，不上传未授权论文。

- Install / Discover：技能被发现或导入成功，能引用 references 文档。
- Deep reading：一次完成核心流程，并按原文编号讲图、公式、表格。
- Quick reading：请求略读时不展开所有公式。
- Figure explanation：按真实箭头、输入、输出逐步解释，不猜测不可读内容。
- Missing evidence：只给摘要时，明确无法确定图表和实验细节。
- Reproduction：无可访问代码时不声称已读取或运行。
- Presentation：输出可口述讲稿，自测默认不公布答案。
- Language：英文请求得到英文输出，中文请求得到中文输出。

每项以 Pass / Fail / Not tested 记录，并保留可核验的输出或链接。欢迎通过 Issue 报告不兼容情况。
