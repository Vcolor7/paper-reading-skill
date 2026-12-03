# DeepSeek Harness · 论文精读

## 安装

打开 DeepSeek Harness 客户端的「插件 → 添加插件」，输入：

```text
github:Vcolor7/paper-reading-skill
```

安装并启用「论文精读」。本地安装时，先克隆仓库或下载并解压源码，再在「添加插件」窗口输入含 `package.json` 的仓库根目录的绝对路径。

## 使用

新建对话，提供论文 PDF 或工作区论文文件，输入：

```text
请调用 paper-reading 技能，按照完整流程精读这篇论文。
```

可指定略读、逐图讲解、公式推导、组会汇报或代码复现。

## 插件说明

插件版本 1.0.0，基于 DSH 的 bundle 和 skill provider 接口，读取包内论文阅读指令。无额外依赖，不新增工具，不主动联网或修改用户文件。若已安装同名本地 Skill，宿主可能按优先级选用本地版本。

安装问题可在 [Issues](https://github.com/Vcolor7/paper-reading-skill/issues) 反馈，并附客户端版本及错误信息。

[项目首页](https://github.com/Vcolor7/paper-reading-skill) · MIT · Vcolor7
