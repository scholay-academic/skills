# Scholay Skills

![Scholay Skills animated workflow banner](assets/readme-hero.svg)

<p align="center">
  <strong>A curated index of open-source agent skills for research, arranged by Scholay Workbench's tasks.</strong><br>
  <span>科研 AI Skills 精选索引：只收链接，注明原项目，按学术工作台的任务分类，长期更新</span>
</p>

<p align="center">
  <a href="#索引">索引</a>
  ·
  <a href="#workbench-的入口技能">Workbench 的入口技能</a>
  ·
  <a href="CONTRIBUTING.md">推荐 / 自荐</a>
  ·
  <a href="#english">English</a>
  ·
  <a href="https://www.scholay.com">scholay.com</a>
</p>

---

## 宗旨

给 Claude Code、Codex 等 AI 助手用的 skill 越来越多，其中做科研的那部分散落在各处，质量也参差不齐。这个仓库把它们按科研流程整理成一份索引，方便研究者按需查找。

- **只放链接，不放代码。** 每一条都指向原项目，安装、许可证、更新都以原项目为准。
- **注明来源。** 每条写明原仓库和许可证；许可证一栏写「未声明」的项目，按默认保留所有权利对待，使用前请看原项目说明。
- **按任务分类。** 分类和 [Scholay Workbench](https://github.com/scholay-academic/workbench) 助手的任务一一对应：检索、写作、图表、分析、审稿、幻灯片、专利；每条还标出它能用在哪几项任务上。
- **长期更新。** 每周自动检查一次链接，仓库失效、改名或归档的条目会被标出，不会悄悄删掉。
- **收录不等于推荐。** 我们只按公开信息写一句话简述，没有逐个审计代码。skill 能让助手执行命令、读写文件，安装前请自己读一遍它的 `SKILL.md`。

> 发现好用的科研 skill，欢迎到 [issues](https://github.com/scholay-academic/skills/issues/new/choose) 推荐或自荐，规则见 [CONTRIBUTING.md](CONTRIBUTING.md)。

---

## 索引

最近整理：2026-12-11。

<!-- index:start -->

共 33 个项目。条目按收录时间排列，新的在后。数据源是 [`index.json`](index.json)。

- [综合技能库](#综合技能库)
- [检索、综述与文献管理](#检索综述与文献管理)
- [论文写作与修改](#论文写作与修改)
- [图表](#图表)
- [审稿与反馈](#审稿与反馈)
- [学科专用](#学科专用)
- [同类索引](#同类索引)

### 综合技能库

覆盖科研多个环节的成套技能。

项目|简述|Workbench 任务|许可证
---|---|---|---
[scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)|面向自然科学的大型技能库，一百多个经过验证的技能，覆盖数据库查询、生物信息、化学、数据分析等。|综合、检索、分析、图表|MIT
[AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs)|面向 AI 研究与工程的技能库，从训练、评测到实验管理，可用于多种 AI 助手。|综合、分析|MIT
[academic-research-skills](https://github.com/Imbad0202/academic-research-skills)|Claude Code 的学术研究全流程技能：调研、写作、审阅、修改、定稿。|综合、检索、写作、审稿|见原项目
[academic-research-skills-codex](https://github.com/Imbad0202/academic-research-skills-codex)|上一条的 Codex 版本，强调人在回路的研究流程。|综合、检索、写作、审稿|见原项目
[claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar)|半自动科研助手配置，覆盖选题、编程、实验、写作，支持 Claude Code、Codex CLI、Kimi Code CLI、OpenCode。|综合|MIT
[codex-claude-academic-skills](https://github.com/zLanqing/codex-claude-academic-skills)|三个中文学术技能：文献阅读报告与学术 PPT/Word、论文写作、科学计算。|写作、分析、幻灯片|MIT
[qinyan-academic-skills](https://github.com/LeonChaoX/qinyan-academic-skills)|多语言学术技能库，一百八十多个技能，覆盖文献发现、科学写作、基金申请等。|综合|MIT
[research-skills](https://github.com/luwill/research-skills)|把常用科研经验和流程封装成的一组技能。|检索、幻灯片|未声明
[flonat-research](https://github.com/flonat/flonat-research)|给博士研究者的 Claude Code + Codex 配置：技能、子代理、hooks 和规则。|检索、写作、幻灯片|MIT
[open-scholar-skill](https://github.com/joshzyj/open-scholar-skill)|学术研究用的 Claude Code 插件。|综合|见原项目
[spark-to-paper-skills](https://github.com/Spark-To-Paper-Skills/spark-to-paper-skills)|输入一句研究想法，自动读文献、设计并运行实验、写出论文初稿。|综合、分析、写作、图表|MIT

### 检索、综述与文献管理

项目|简述|Workbench 任务|许可证
---|---|---|---
[Deep-Research-skills](https://github.com/Weizhena/Deep-Research-skills)|结构化深度调研技能，关键节点由人确认，支持 Claude Code、OpenCode、Codex。|检索|MIT
[AI-Powered-Literature-Review-Skills](https://github.com/stephenlzc/AI-Powered-Literature-Review-Skills)|八个阶段的系统性文献综述流程，多代理并行，中英双语说明。|检索|MIT
[literature-review-skills](https://github.com/xingtaxueshu/literature-review-skills)|五个文献综述技能：问题提炼、综述模块、方法比较、矛盾梳理、研究空白发现。|检索|MIT
[agent-research-skills](https://github.com/lingzhi227/agent-research-skills)|Claude Code 的系统性学术文献综述技能。|检索|未声明
[gs-skills](https://github.com/cookjohn/gs-skills)|通过 Chrome DevTools MCP 使用 Google Scholar：检索、引用追踪、全文获取、导出到 Zotero。|检索|MIT
[scientific-skills](https://github.com/yorkeccak/scientific-skills)|用自然语言检索 PubMed、arXiv、bioRxiv、ChEMBL、临床试验等科学数据库。|检索|MIT
[zotero-skill](https://github.com/congcongwang0122/zotero-skill)|读取 Zotero 某个分类下的全部文献，整理总结并生成长篇综述。|检索|未声明
[zotero-skills](https://github.com/WenyuChiou/zotero-skills)|Zotero 增删改查：本地 API 读、Web API 写，支持标签、笔记、合并重复条目、PDF 附件。|检索|MIT

### 论文写作与修改

项目|简述|Workbench 任务|许可证
---|---|---|---
[academic-paper-skills](https://github.com/lishix520/academic-paper-skills)|论文规划与写作的两个技能（策划、撰写），带质量检查点。|写作|MIT
[Nature-Paper-Skills](https://github.com/Boom5426/Nature-Paper-Skills)|按 Nature 系期刊风格起草、修改、自查和返修稿件的技能。|写作、审稿|MIT
[latex-paper-skills](https://github.com/yunshenwuchuxun/latex-paper-skills)|模块化的 LaTeX 论文写作、修改与管理技能。|写作|MIT
[codex-academic-paper-skills](https://github.com/AAASS554/codex-academic-paper-skills)|Codex 用的学位论文规划与修改技能，面向软件工程方向。|写作|MIT
[oral-paper-skill](https://github.com/Adkid-Zephyr/oral-paper-skill)|从 883 篇顶会 Oral 论文摘要中归纳共通写法，用来对照改进自己的论文。|写作|未声明

### 图表

项目|简述|Workbench 任务|许可证
---|---|---|---
[academic-figure-skill](https://github.com/TingxiYu/academic-figure-skill)|学术图表生成：理解数据、推荐图表类型、按投稿格式出图。|图表|Apache-2.0

### 审稿与反馈

项目|简述|Workbench 任务|许可证
---|---|---|---
[AI-research-feedback](https://github.com/claesbackman/AI-research-feedback)|给学术研究做审阅和反馈的一组 Claude Code 技能。|审稿、幻灯片|MIT

### 学科专用

面向某一学科的成套技能。

项目|简述|Workbench 任务|许可证
---|---|---|---
[medical-research-skills](https://github.com/aipoch/medical-research-skills)|医学研究技能：方案设计、数据分析、证据整理、学术写作。|分析、写作|MIT
[dyz-med-paper-skills](https://github.com/duyunzhoudyz/dyz-med-paper-skills)|面向中国医生和医学研究生的 32 个技能：PubMed 检索、统计、中英写作、选刊投稿、审稿返修。|检索、分析、写作、审稿|见原项目
[Auto-Empirical-Research-Skills](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills)|社会科学实证研究技能合集，覆盖八个学科，强调可复现。|分析|见原项目
[MGMT-Paper-Skills](https://github.com/HaonanAlex/MGMT-Paper-Skills)|管理学论文写作技能和 MCP 工作流，适用于 Codex 和 Claude。|分析、写作、图表|见原项目
[healthvietnam.com](https://github.com/healthvietnam/healthvietnam.com)|面向医学科普检索、检验指标解读、临床公式计算与东南亚多语健康导航的 5 个技能及远程 MCP。|检索、分析|见原项目

### 同类索引

别人整理的科研 skills 合集，可以互相参照。

项目|简述|Workbench 任务|许可证
---|---|---|---
[Awesome-Scientific-Skills](https://github.com/InternScience/Awesome-Scientific-Skills)|开放的科研 Agent Skills 精选合集。|—|MIT
[AcademicForge](https://github.com/HughYau/AcademicForge)|学术写作与研究技能合集，按需配置。|—|见原项目

<!-- index:end -->

---

## Workbench 的入口技能

[`workbench/`](workbench/) 是 Scholay Workbench 助手实际使用的 8 个入口技能，每项任务一个。它们调用的是 Workbench 自己的工具（资料库、版本、引用检查、隔离构建等），**离开 Workbench 不能直接使用**，放在这里供阅读和参考。

技能|任务
---|---
[`scholay-assistant`](workbench/scholay-assistant/)|在项目里做有证据的研究任务，把已完成的和待确认、未核实的分开
[`scholay-search`](workbench/scholay-search/)|从资料库自己的记录和原文做文献综述，注明每句话的出处和没找到的内容
[`scholay-writing`](workbench/scholay-writing/)|写作和修改稿件，保留已认可的模板和引用规范
[`scholay-figures`](workbench/scholay-figures/)|用项目数据制作科研图表，带单位、图例和可编辑的源文件
[`scholay-analysis`](workbench/scholay-analysis/)|在隔离环境里分析数据，代码、输入和结果放在一起
[`scholay-peer-review`](workbench/scholay-peer-review/)|投稿前审阅稿件，每条意见对应到原文位置和证据
[`scholay-slides`](workbench/scholay-slides/)|根据稿件和资料准备学术报告的内容
[`scholay-patent`](workbench/scholay-patent/)|起草、检查和修改专利申请，修改不超出原申请的范围

它们的源文件在 workbench 仓库的 `resources/skills/`，这里是副本：[`workbench/SOURCE`](workbench/SOURCE) 记着同步自哪个提交，`scripts/sync_workbench_skills.sh` 负责同步。要改请到 workbench 仓库改。

Workbench 目前还不会自动读取或安装上面索引里的社区技能；让引擎接入外部技能是规划中的功能。在那之前，`index.json` 里每条的 `tasks` 字段已经标好了它对应 Workbench 的哪项任务。

### 早期技能

本仓库最早发布的五个技能（`literature-discovery`、`source-intake`、`corpus-building`、`evidence-review`、`research-writing`）已移到 [`legacy/`](legacy/)，内容不变、不再更新。原来从仓库根目录加载它们的，请把路径改成 `legacy/<技能名>`。

## 维护

```bash
python3 scripts/build_readme.py           # 由 index.json 生成上面的索引
python3 scripts/check_links.py            # 检查每个仓库：失效、改名、归档、许可证变化
scripts/sync_workbench_skills.sh          # 从 workbench 仓库同步入口技能
```

新增或修改条目只改 `index.json`（格式见 `index.schema.json`），再运行 `build_readme.py`。每周一和每个改动索引的 PR 都会自动检查。

---

## English

Scholay Skills is a curated index of open-source agent skills for academic research (Claude Code, Codex and other agents), arranged by the tasks of the [Scholay Workbench](https://github.com/scholay-academic/workbench) assistant, together with a copy of the Workbench's own entry skills.

- **Links only.** Every entry points to its original repository; installation, licence and updates are the original project's. Nothing from listed projects is copied here.
- **Machine-readable.** [`index.json`](index.json) is the source; each entry gives the repository, its licence, its number of `SKILL.md` files and the Workbench tasks it serves. The README's index is generated from it.
- **Kept current.** A weekly check flags entries whose repository is gone, renamed or archived, or whose licence changed.
- **Listed is not endorsed.** Descriptions are written from public information; the code has not been audited. A skill can make an agent run commands and change files, so read its `SKILL.md` before installing it.
- **`workbench/`** holds the Workbench's eight entry skills, synced from `resources/skills/` of the workbench repository. They call the Workbench's own tools and do not work without it. **`legacy/`** keeps the five skills this repository first published, unchanged.

Suggest a skill through [issues](https://github.com/scholay-academic/skills/issues/new/choose); see [CONTRIBUTING.md](CONTRIBUTING.md).

## 声明

索引中的项目均归其作者所有，本仓库只提供链接和简述。如果你是项目作者，希望修改简述或不被收录，请开一个 issue，我们会尽快处理。

`workbench/` 和 `legacy/` 中的技能由 Scholay 编写，许可证见 [`LICENSE`](LICENSE)（MIT）。
