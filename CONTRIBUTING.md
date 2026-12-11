# 推荐与自荐

欢迎推荐科研用的 agent skill，也欢迎作者自荐。请用 [推荐 skill](https://github.com/scholay-academic/skills/issues/new?template=recommend.yml) 模板开 issue，也可以直接提 PR 修改 `index.json`。

## 收录标准

- **公开仓库。** 地址能打开，不需要登录或付费才能看到 skill 本身。
- **和科研有关。** 检索、阅读、文献管理、实验、分析、写作、图表、审稿、投稿等任一环节。
- **真的是 skill。** 仓库里有可用的 `SKILL.md`（或同类的 agent 指令文件），不是只有一篇介绍文章。
- **说明清楚。** README 写了做什么、怎么装；最好声明许可证。
- **仍在维护。** 已归档或一年以上没有更新的仓库，一般不收；已收录的会标出。

## 条目格式

索引的数据源是 `index.json`，README 里的表格由它生成。新增一条就在 `entries` 末尾加一个对象：

```json
{
  "repo": "owner/repo",
  "name": "repo",
  "category": "search",
  "tasks": ["search", "writing"],
  "summary": "一句话简述，写它做什么、适合谁，不超过 60 字。",
  "license": "MIT",
  "branch": "main",
  "skill_files": 3,
  "added": "2026-12-11"
}
```

- `category` 取 `categories` 里的一个 id；`tasks` 取 `tasks` 里的键，写它能用在 Workbench 的哪几项任务上。学科专用的条目再加一个 `field`。
- 简述用自己的话写，不要照抄原项目的宣传语，不写星标数之类会变的数字。
- `license` 写 SPDX 名称（MIT、Apache-2.0 等）；GitHub 识别不出时写「见原项目」，没有许可证写「未声明」。
- `skill_files` 是仓库里 `SKILL.md` 的个数，为 0 的不收（同类索引除外）。
- 改完运行 `python3 scripts/build_readme.py` 重新生成 README，再提交。完整格式见 `index.schema.json`。

## 不会做的事

- 不复制原项目的代码或文档到本仓库。
- 不因为付费或互推而收录或调整排序。

## 移除与修改

链接失效、仓库归档或改名时，每周的自动检查会开一个 issue 列出来，由维护者核实后修改。作者希望修改简述或撤下条目，开 issue 说明即可。
