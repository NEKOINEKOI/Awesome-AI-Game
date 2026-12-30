# Awesome AI Game

<!-- TOMOAI:LANG:BEGIN -->
[中文](README.md) · **English**
<!-- TOMOAI:LANG:END -->

A beginner’s guide to making your first game with an AI coding assistant. Pick a small idea, estimate the work, and build something a friend can play.

**[Read online](https://nekoinekoi.github.io/Awesome-AI-Game/) · [Copy the agent prompt](#use-with-an-ai-agent) · [Download ZIP](https://github.com/NEKOINEKOI/Awesome-AI-Game/archive/refs/heads/main.zip)**

The handbook and source notes are in **Simplified Chinese**. The prompt below asks your agent to explain them in your language. You can read the handbook without installing anything.

## Where should I start?

| I want to… | Open this |
| --- | --- |
| Make my first game | [Beginner roadmap](humans/04_零基础AI做游戏路线图.md) · [From idea to release](humans/01_游戏开发全链路.md) |
| Try a small project tonight | [Run a weekend market stall in one HTML file](https://nekoinekoi.github.io/Awesome-AI-Game/#page-48) |
| See how developers used AI in shipped games | [Lost Bitcoin, Shelf-Made Tycoon and Slotbound](https://nekoinekoi.github.io/Awesome-AI-Game/#page-49) |
| Estimate time and cost | [Planning examples for 10 game types](https://nekoinekoi.github.io/Awesome-AI-Game/#page-50) |
| Publish and get paid as an individual | [Six distribution routes, payouts and licensing](https://nekoinekoi.github.io/Awesome-AI-Game/#page-51) |
| Find an idea worth playing twice | [Genre overview](humans/02_游戏类型总览.md) · [18 genres](humans/genres/README.md) · [Game mechanics](humans/mechanics/README.md) |
| Design a portrait H5 mini-game | [Five mechanic families and AI specs](humans/10_竖屏小游戏机制与复刻.md) |
| Lock a consistent art style for AI assets | [Visual styles and prompt skeleton](humans/11_游戏美术风格与视觉提示词.md) |
| Add sound that actually plays and feels right | [Web Audio, feedback layering and acceptance checks](humans/12_游戏声音与反馈.md) |
| Test a build before calling it done | [Playtest questions, session flow and short survey](humans/13_试玩与验收.md) |
| Choose a tool or understand a term | [Technology guide](humans/05_游戏技术选型指南.md) · [Glossary](humans/03_游戏术语词典.md) |

## Use with an AI agent

**Paste this into an agent that can read public GitHub files.** It works as a first request without filling in a template. If you already have a game idea, replace the first paragraph.

```text
I'm new to game development. I have two hours tonight, a browser and
no budget. Help me plan a tiny game where I run a weekend market stall.
Reply in the language I normally use with you.

Use https://github.com/NEKOINEKOI/Awesome-AI-Game as a read-only reference.
Read README.md and AGENTS.md first. Then open these files on main:
- agents/00_启动提示词.md
- humans/06_热门AI小游戏拆解与预算.md
- humans/08_新手工期与成本.md

If you cannot read a file, name it and ask me to attach it.
Cite the files you actually used and explain one rule from the stall example.

Give me a one-screen plan: what the player does, what makes a choice
interesting, how a round ends, and what to leave out tonight.
Break the two hours into tasks and give me three ways to test the result.
Stop after the plan. Do not install tools or modify files yet.
```

**What should come back?** A useful answer explains why skipping an early order might earn you more money later. If you only get a generic list of engines, check that your agent could read the [worked example](humans/06_热门AI小游戏拆解与预算.md).

When the plan looks right, open an empty game folder outside this repository and send this follow-up.

```text
Build the agreed game in the empty game folder I opened, using one
self-contained index.html file. Keep the handbook unchanged.
Use no external services or paid assets. Tell me how to open the file,
run as many of the three checks as you can, and flag anything I need to test.
```

A repository link gives a capable agent a reference for this task. It does not install a skill, grant file access or permanently connect future chats.

## Get a local copy

**Without Git** · [Download the ZIP](https://github.com/NEKOINEKOI/Awesome-AI-Game/archive/refs/heads/main.zip), extract it, then open **docs/index.html** in your browser. Keep the assets folder beside it. Download a fresh ZIP when you want an update.

**With Git** · Run these commands in the folder where you keep reference material.

```sh
git clone https://github.com/NEKOINEKOI/Awesome-AI-Game.git
cd Awesome-AI-Game
```

Open **docs/index.html** to read offline. To update a cloned copy, run `git pull --ff-only` inside `Awesome-AI-Game`.

**If your agent cannot browse GitHub**, give it read access to the extracted or cloned folder. Replace the GitHub URL in the prompt with the full folder path. For a chat that only accepts uploads, attach [README.md](README.md), [AGENTS.md](AGENTS.md), the [starter prompt](agents/00_启动提示词.md), [web game examples](humans/06_热门AI小游戏拆解与预算.md) and [budget guide](humans/08_新手工期与成本.md).

## Reference library

| Folder | What you’ll find |
| --- | --- |
| [humans/](humans/) | Illustrated guides, case studies and budget examples |
| [agents/](agents/) | [Workflow](agents/01_开发工作流.md) · [Prompt library](agents/06_提示词库.md) · [Common pitfalls](agents/07_避坑指南.md) |
| [Projects and tools](agents/) | [Open source games](agents/02_开源项目.md) · [Assets](agents/03_资料库与数据源.md) · [AI tools](agents/04_AI工具链.md) · [Skills](agents/05_Skills合集.md) · [Official tutorials](agents/08_官方文档与教程.md) |
| [data/resources.json](data/resources.json) | Machine-readable resource index for agents and scripts |

## Contribute

[Report a broken link or share a tested workflow](https://github.com/NEKOINEKOI/Awesome-AI-Game/issues). For new resources, follow the [inclusion criteria](templates/资源收录标准.md).

<details>
<summary>Rebuild the website after editing the handbook</summary>

Run from the repository root with Python 3 in your development environment.

```sh
python -m pip install Markdown
python docs/build_site.py
```

Check the generated `docs/index.html` in your browser. Register new pages in `docs/build_site.py` so they appear in navigation and search.

</details>

## License

Original documentation is licensed under [CC BY-NC-SA 4.0](LICENSE). Learning from the guide does not automatically apply that license to a game you create independently. Check the terms before reusing text, code or assets. Third-party resources retain their own licenses. Review external scripts before running them.

<!-- TOMOAI:FOOTER:BEGIN -->
---

## About the Author & License

I'm Zhijing (TOMOAI), an AI content creator behind the WeChat Official Account and WeChat Channels account "智井AI", covering hands-on AI tool reviews and practical workflows.

This project and all other TOMOAI open projects are **for personal learning and self-use only. No commercial use** (including but not limited to selling, renting, integrating into paid products, offering paid services, or using in a commercial environment). Third-party dependencies, tools and assets keep their own licenses. See [LICENSE](LICENSE) for details.

<div align="center">

| WeChat Official Account · 智井AI | WeChat Channels · 智井AI |
| :---: | :---: |
| <img src="docs/assets/wechat-public-account.png" alt="智井AI WeChat Official Account" width="220" /> | <img src="docs/assets/video-channel.png" alt="智井AI WeChat Channels" width="220" /> |

Scan to follow for AI tool reviews and practical updates. Star the repo if it helps.

[@NEKOINEKOI](https://github.com/NEKOINEKOI) · 智井AI · TOMOAI

</div>
<!-- TOMOAI:FOOTER:END -->
