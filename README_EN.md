# Paper Reading Skill

[简体中文](README.md) · [MIT License](LICENSE) · [Changelog](CHANGELOG.md)

An Agent Skill for understanding research papers beyond their abstracts. It connects research motivations to model data flow, equations, figures, experimental evidence, presentation scripts, and comprehension checks. Designed especially for computer vision, deep learning, aerial vision, and tiny object detection, with an adaptable workflow for other fields.

## Quick install

**DeepSeek Harness (DSH) bundle v1.2.0:** enter `https://github.com/Vcolor7/paper-reading-skill` (or `github:Vcolor7/paper-reading-skill`) in Plugins → Add plugin. See the [DSH guide](docs/DSH.md). Live client installation is not yet verified; ordinary DeepSeek chat uses the standalone edition below.


**Ordinary AI chats (DeepSeek, Kimi, Doubao, Qwen, etc.):** [download the standalone Markdown edition](https://github.com/Vcolor7/paper-reading-skill/raw/refs/heads/main/downloads/paper-reading-universal.md), attach it with the paper or paste its contents. All five reference guides are embedded. This is prompt-based use, not native Skill installation; client behavior has not been individually tested.


[![Download Skill ZIP](https://img.shields.io/badge/download-Skill%20ZIP-blue)](https://github.com/Vcolor7/paper-reading-skill/raw/refs/heads/main/downloads/paper-reading.zip) · [Installation guide](docs/INSTALL.md) · [Compatibility checklist](docs/COMPATIBILITY.md)

**Web:** upload the downloaded ZIP directly using the custom Skills interface in a supported Claude or ChatGPT account.

**Local project:** run the following from the project where you want the skill installed:

```bash
git clone https://github.com/Vcolor7/paper-reading-skill.git
python paper-reading-skill/scripts/install.py --agent codex
```

Replace `codex` with `claude` or `cursor` as needed. On Windows, use `py -3` if appropriate. The installer uses Python 3.9+ and only copies local files; existing installations are not overwritten. The skill itself needs no Python runtime.

## Features

| Mode | Output |
|---|---|
| Deep reading | One-pass explanation of key sections, methods, figures, equations and experiments |
| Quick reading | Motivation, method, evidence, limitations and whether to read further |
| Focused explanation | Specific figures, tables, equations or modules |
| Research presentation | Opening script, slide outline and figure narration |
| Comprehension check | Progressive questions and on-demand answers |
| Reproduction planning | Official code mapping, environment, data and evaluation plan |

## Usage

This is a Markdown instruction package following the [Agent Skills specification](https://agentskills.io/specification), not a standalone application. No Python dependencies are required.

For a Skills-enabled agent, copy the entire `paper-reading/` folder, including `references/`, into the location specified by your host, or import it using the host's documented workflow. Activate the skill and provide a paper PDF, text, or accessible link. Installation and automatic activation vary by host.

For ordinary AI chats, attach or paste `SKILL.md` and the relevant reference files along with your paper. Automatic skill discovery and reference-file access are not guaranteed.

```text
Use the paper-reading skill to explain this paper in English in a single response.
Start with motivation and architecture, explain each key figure and module,
then analyze experiments, limitations and novelty. Finish with a lab meeting
opening script and comprehension questions.
```

See examples for [deep reading](examples/deep-reading.md), [quick reading](examples/quick-reading.md), [presentations](examples/presentation.md), and [reproduction](examples/reproduction.md). The skill instructions are primarily in Simplified Chinese and explicitly support user-selected output languages.

## Structure

- `paper-reading/SKILL.md`: metadata, routing, core workflow and quality checks.
- `paper-reading/references/`: detailed reading, figure, experiment, presentation and reproduction guides.
- `examples/`: illustrative prompts and expected output structure, not measured evaluation results.

## Limitations and contribution

Paper access, PDF rendering, web retrieval and code execution depend on the host. Verify formulas, numerical results, and reproduction claims against the original paper. Cross-platform runtime testing has not been completed. This repository contains no third-party paper PDFs, figures, datasets or weights.

Issues and pull requests are welcome. Do not submit confidential materials or third-party content without permission. Original instructions and examples are distributed under the [MIT License](LICENSE); third-party materials retain their own licenses.
