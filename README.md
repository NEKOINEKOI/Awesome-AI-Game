# Awesome AI Game · 零基础 AI 游戏开发知识库

**人类看得懂，AI Agent 用得上。**

想做游戏，但不会编程、不懂游戏引擎、不知道去哪找素材？这份知识库整理了游戏基础认知、技术选型、开发工作流、开源项目、免费素材、AI 工具、Skills 和避坑经验。你可以自己阅读，也可以让具备文件读取能力的 Agent 按需查询。

由 **TOMOAI · 智井AI** 整理维护。当前为 V0.1 初版，持续完善。

公众号：智井AI

**在线阅读**：网页版叫「AI 游戏白皮书」。访问 `https://nekoinekoi.github.io/Awesome-AI-Game/` 可直接以网页形式阅读全部「给人看」的内容（侧边栏目录、全文搜索、紫色主题）。网页由 `docs/index.html` 生成；源文件变动后运行 `pip install markdown && python docs/build_site.py` 更新（在仓库根目录执行）。

## 快速开始

| 我想做什么 | 从这里开始 |
| --- | --- |
| 我完全没做过游戏 | [零基础路线图](humans/04_零基础AI做游戏路线图.md) |
| 我想了解已发售游戏的做法和收入 | [商业游戏案例库](humans/07_商业游戏案例库.md) |
| 我想算时间和预算 | [新手工期与成本](humans/08_新手工期与成本.md) |
| 我想知道热门小游戏怎么玩、做一个要多少钱 | [案例拆解与预算](humans/06_热门AI小游戏拆解与预算.md) |
| 我不知道有哪些游戏类型 | [类型总览](humans/02_游戏类型总览.md) |
| 我想知道游戏为什么好玩 | [机制百科](humans/mechanics/README.md) |
| 我不知道选哪个技术 | [技术选型指南](humans/05_游戏技术选型指南.md) |
| 我想让 AI 帮我做游戏 | [启动提示词](agents/00_启动提示词.md) |
| 我只想找素材或 Skill | [资源导航](agents/03_资料库与数据源.md) · [Skills 合集](agents/05_Skills合集.md) |

## 给人看的游戏认知

- [游戏开发全链路](humans/01_游戏开发全链路.md)
- [游戏类型总览](humans/02_游戏类型总览.md) · [类型百科](humans/genres/README.md)
- [游戏术语词典](humans/03_游戏术语词典.md)
- [零基础 AI 做游戏路线图](humans/04_零基础AI做游戏路线图.md)
- [游戏技术选型指南](humans/05_游戏技术选型指南.md)
- [游戏机制百科](humans/mechanics/README.md)

## 给 Agent 用的资料

- [AGENTS.md](AGENTS.md)：检索规则和执行边界
- [启动提示词](agents/00_启动提示词.md) · [开发工作流](agents/01_开发工作流.md)
- [开源项目](agents/02_开源项目.md) · [资料库与数据源](agents/03_资料库与数据源.md)
- [AI 工具链](agents/04_AI工具链.md) · [Skills 合集](agents/05_Skills合集.md)
- [提示词库](agents/06_提示词库.md) · [避坑指南](agents/07_避坑指南.md) · [官方文档与教程](agents/08_官方文档与教程.md)
- [资源收录标准](templates/资源收录标准.md) · [机器可读索引](data/resources.json)

这两个入口只代表阅读方式，全部资料均可供人类和 Agent 查阅。

## 如何交给自己的 Agent

1. 下载仓库 ZIP、克隆仓库，或让 Agent 在具备网络访问能力时读取仓库。
2. 将知识库放在游戏项目之外的独立目录，或以只读方式提供给 Agent。
3. 复制启动提示词，填写游戏想法、目标平台、预算和开发经验。
4. 让 Agent 先输出最小可玩方案，再开始开发。没有读取权限时，手动提供所需 Markdown。

仓库是参考资料，不是能够自动安装全部工具的 Skill；不保证任何 Agent 都能只靠一个链接获取全部文件。

## 资源声明

资源可能随时间变化。收录不等于亲测、推荐所有用途或授权商用；请核验原始许可证、工具服务条款和实际版本。不要直接执行第三方 Skill 中的未知脚本。

## 参与维护与授权

欢迎通过 Issues 提交失效链接、补充素材和可复现的踩坑经验；通过 PR 修改时请参照[资源收录标准](templates/资源收录标准.md)。

原创文档采用 [CC BY-NC-SA 4.0](LICENSE)。第三方链接、素材、代码、商标分别遵循原权利方条款。使用知识学习或独立创作游戏，不会仅因参考本仓库而自动使游戏适用此许可证；复制、改编本文档或第三方素材时另行核验授权。

---

## 关注智井AI

我是 TOMOAI（智井AI），持续分享 AI 工具测评和实战方法。如果这份知识库对你有帮助，欢迎关注公众号和视频号，也可以前往 [我的 GitHub 主页](https://github.com/NEKOINEKOI)浏览更多项目。

<div align="center">

| 公众号「智井AI」 | 视频号「智井AI」 |
| :---: | :---: |
| <img src="./docs/assets/wechat-public-account.png" alt="智井AI 公众号二维码" width="240" /> | <img src="./docs/assets/video-channel.png" alt="智井AI 视频号二维码" width="240" /> |

</div>
