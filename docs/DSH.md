# DeepSeek Harness 论文精读插件 / Paper reading bundle

插件包版本：1.2.0；复用原生 Skill 1.1.0 和通用单文件版。此插件是社区适配，不是 DeepSeek 官方插件。

## 网页端安装 / Web installation

在 DeepSeek Harness 的 **插件 → 添加插件** 输入：

```text
https://github.com/Vcolor7/paper-reading-skill
```

如版本要求 GitHub 包地址格式，改用：

```text
github:Vcolor7/paper-reading-skill
```

确认来源、检查权限提示后安装，启用「论文精读 / Paper reading」。新建会话并要求使用 paper-reading 技能精读提供的论文。若提示已经安装旧版本，请按界面正常更新或卸载旧插件后重新安装。

## CLI 安装 / CLI installation

在使用 web profile 的 DSH 环境执行：

```bash
dsh plugin --profile web add github:Vcolor7/paper-reading-skill
```

如果使用其他 profile，将 web 替换为实际 profile。也可以克隆仓库，在添加插件框输入该仓库根目录的绝对路径。

## 工作方式 / How it works

- 根目录 package.json 声明 DSH bundle，cordis.patch.yml 注册 Host 插件。
- Host 通过 ctx.skills.registerProvider 提供 paper-reading 技能。模型加载技能时读取包内的通用 Markdown（包含五份参考指南），无需访问其他文件或联网获取指令。
- 没有依赖、构建步骤、安装生命周期脚本、新增模型工具、后台服务或额外凭据。Node 的文件读取仅用于包内指令；宿主本身的模型调用与论文访问仍受原有权限控制。
- 若同时手动安装了同名 Skill，DSH 的发现优先级可能选择另一份；为了验证插件，请在没有同名本地 Skill 的项目中测试。
- 禁用或卸载插件后，其注册随宿主生命周期清理。不删除本地论文，不改写用户 Skill 目录。

## 验证 / Verify

安装后新建会话，输入「请调用 paper-reading 技能，精读我上传的论文，并先讲清楚研究动机、输入输出和 Fig. 1」。确认技能出现在当前会话的技能目录或调用记录中，不能仅凭模型声称已加载判断成功。

本实现基于当前 DSH 官方源码文档的 bundle 和 skill provider 接口；未在真实 DSH 网页端完成安装及调用测试，旧版本兼容性未确认。若失败，请记录 DSH 版本、安装提示与激活错误；不要为安装本插件而全局放开不必要的权限。也可使用原生 Skill：将 paper-reading 文件夹复制到项目的 .dsh/skills/，或 DSH 实际用户数据目录的 skills/ 下。

官方参考：[Host bundle](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/preset/agent-preset/skills/dsh-doc/references/host-plugin.md) · [Skills registry](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/subsystems/skills.md)

MIT · Vcolor7
