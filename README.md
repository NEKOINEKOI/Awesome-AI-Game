# Awesome AI Game

<!-- TOMOAI:LANG:BEGIN -->
**中文** · [English](README.en.md)
<!-- TOMOAI:LANG:END -->

一份零基础用 AI 编程助手做第一款游戏的入门手册。选一个小想法，估算工作量，做出来让朋友能玩。

**[在线阅读](https://nekoinekoi.github.io/Awesome-AI-Game/) · [复制 Agent 提示词](#use-with-an-ai-agent) · [下载 ZIP](https://github.com/NEKOINEKOI/Awesome-AI-Game/archive/refs/heads/main.zip)**

手册与源码笔记均为**简体中文**。下方的提示词会要求你的 Agent 用你平时使用的语言讲解。不需要安装任何东西就能读。

## 从哪里开始？

| 我想…… | 打开这个 |
| --- | --- |
| 做第一款游戏 | [零基础路线图](humans/04_零基础AI做游戏路线图.md) · [从想法到发布](humans/01_游戏开发全链路.md) |
| 今晚先做一个小项目 | [用一个 HTML 文件开一个周末集市摊位](https://nekoinekoi.github.io/Awesome-AI-Game/#page-48) |
| 看开发者怎么在已上线游戏里用 AI | [Lost Bitcoin、Shelf-Made Tycoon 和 Slotbound](https://nekoinekoi.github.io/Awesome-AI-Game/#page-49) |
| 估算时间和成本 | [10 种游戏类型的规划示例](https://nekoinekoi.github.io/Awesome-AI-Game/#page-50) |
| 个人发布并收款 | [六条分发路径、收益与授权](https://nekoinekoi.github.io/Awesome-AI-Game/#page-51) |
| 找一个值得玩第二遍的想法 | [类型总览](humans/02_游戏类型总览.md) · [18 种类型](humans/genres/README.md) · [游戏机制](humans/mechanics/README.md) |
| 设计竖屏 H5 小游戏 | [五类机制家族与 AI 规格](humans/10_竖屏小游戏机制与复刻.md) |
| 给 AI 素材定一个统一的美术风格 | [视觉风格与提示词骨架](humans/11_游戏美术风格与视觉提示词.md) |
| 加上能播放、手感也对的声音 | [Web Audio、反馈分层与验收检查](humans/12_游戏声音与反馈.md) |
| 在说完成之前先测一遍 | [试玩问题、流程与简短问卷](humans/13_试玩与验收.md) |
| 选工具或弄懂一个术语 | [技术选型指南](humans/05_游戏技术选型指南.md) · [术语词典](humans/03_游戏术语词典.md) |

## 配合 AI Agent 使用

**把下面这段发给能读公开 GitHub 文件的 Agent。** 不用填模板就能作为第一句请求。如果你已经有游戏想法，替换第一段即可。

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

**应该收到什么？** 一份有用的回答会解释：为什么今晚少接一个订单，反而可能让你后面赚得更多。如果只回来一堆引擎清单，检查 Agent 是否真的读到了[完整示例](humans/06_热门AI小游戏拆解与预算.md)。

方案确认后，在本仓库之外打开一个空的游戏目录，发这段后续请求。

```text
Build the agreed game in the empty game folder I opened, using one
self-contained index.html file. Keep the handbook unchanged.
Use no external services or paid assets. Tell me how to open the file,
run as many of the three checks as you can, and flag anything I need to test.
```

给 Agent 一个仓库链接，只是为这次任务提供只读参考。它不会安装 skill、授予文件权限，也不会永久连上之后的对话。

## 在本地拿一份

**不用 Git** · [下载 ZIP](https://github.com/NEKOINEKOI/Awesome-AI-Game/archive/refs/heads/main.zip)，解压后在浏览器打开 **docs/index.html**。assets 文件夹要放在旁边。需要更新时重新下载一份 ZIP。

**用 Git** · 在放参考资料的目录运行：

```sh
git clone https://github.com/NEKOINEKOI/Awesome-AI-Game.git
cd Awesome-AI-Game
```

打开 **docs/index.html** 离线阅读。更新克隆副本时在 `Awesome-AI-Game` 目录内运行 `git pull --ff-only`。

**如果 Agent 不能浏览 GitHub**，给它已解压或克隆目录的读取权限，把提示词里的 GitHub 链接换成完整文件夹路径。对于只接受上传的对话，附上 [README.md](README.md)、[AGENTS.md](AGENTS.md)、[启动提示词](agents/00_启动提示词.md)、[网页游戏示例](humans/06_热门AI小游戏拆解与预算.md) 和 [预算指南](humans/08_新手工期与成本.md)。

## 参考资料库

| 目录 | 内容 |
| --- | --- |
| [humans/](humans/) | 图解指南、案例研究和预算示例 |
| [agents/](agents/) | [开发工作流](agents/01_开发工作流.md) · [提示词库](agents/06_提示词库.md) · [避坑指南](agents/07_避坑指南.md) |
| [项目与工具](agents/) | [开源项目](agents/02_开源项目.md) · [资料库与数据源](agents/03_资料库与数据源.md) · [AI 工具链](agents/04_AI工具链.md) · [Skills 合集](agents/05_Skills合集.md) · [官方文档与教程](agents/08_官方文档与教程.md) |
| [data/resources.json](data/resources.json) | 给 Agent 和脚本用的机器可读资源索引 |

## 参与贡献

[报告失效链接或分享验证过的流程](https://github.com/NEKOINEKOI/Awesome-AI-Game/issues)。新增资源请遵循[收录标准](templates/资源收录标准.md)。

<details>
<summary>编辑手册后重新构建网站</summary>

在开发环境里从仓库根目录用 Python 3 运行：

```sh
python -m pip install Markdown
python docs/build_site.py
```

在浏览器检查生成的 `docs/index.html`。新页面要在 `docs/build_site.py` 里注册，才会出现在导航和搜索中。

</details>

## 许可

原创文档采用 [CC BY-NC-SA 4.0](LICENSE)。参考本手册不意味着你独立创作的游戏自动受该协议约束。复用文字、代码或素材前请核对条款。第三方资源保留各自许可。运行外部脚本前请先检查。

<!-- TOMOAI:FOOTER:BEGIN -->
---

## 关于作者与许可

我是智井（TOMOAI），AI 自媒体博主，运营微信公众号「智井AI」与同名视频号，内容以 AI 工具测评和实战方法为主。

本项目及 TOMOAI 其他开放项目**仅供个人学习与自用，禁止商用**（包括但不限于销售、出租、集成进付费产品、对外提供有偿服务、在商业环境中使用）。第三方依赖、工具与素材遵循各自许可。完整条款见 [LICENSE](LICENSE)。

<div align="center">

| 微信公众号 · 智井AI | 微信视频号 · 智井AI |
| :---: | :---: |
| <img src="docs/assets/wechat-public-account.png" alt="智井AI 公众号二维码" width="220" /> | <img src="docs/assets/video-channel.png" alt="智井AI 视频号二维码" width="220" /> |

扫码关注，获取 AI 工具测评与实战更新。项目对你有帮助，可以给个 Star。

[@NEKOINEKOI](https://github.com/NEKOINEKOI) · 智井AI · TOMOAI

</div>
<!-- TOMOAI:FOOTER:END -->
