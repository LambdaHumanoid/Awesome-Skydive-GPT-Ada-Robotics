# How the Top 10 works · 综合热度榜

[English homepage](../README.md) · [中文首页](../README.zh-CN.md) · [Public observations / 公开快照](../data/heat.json) · [Scoring code / 计算代码](../scripts/ranking.py)

Skydive and GPT-Ada community entries share the same ranking rules. The official Voyager Spotlight is separate from the community count, engagement data and Top 10. Its three examples share a source and receive no score.

Skydive 与 GPT-Ada 社区条目共用同一套排名规则。Voyager 官方精选的三项演示来自同一来源，单独展示，不计入社区条目总数、互动统计或热榜。

## Project count · 项目总数

The homepage total adds the cards in **Top 10** and the rows in **More projects and recordings**. Each displayed entry counts once, including unranked demos and separate recordings from the same project. Links in task indexes and other sections do not add to the total.

首页总数等于「热度前十」的卡片数加上「更多项目与演示」的列表行数。同一项目的不同演示只要单独展示就分别计数，未上榜的条目也计入总数。任务索引等其他版块的链接不重复计数。

Display numbers run continuously across both sections. Eligible Top 10 cards come first, followed by the remaining ranked entries in heat order. Entries without their own rank follow, newest first by initial catalog time (`indexed_at`) or date (`added`). Ties use descending entry ID. A display number alone does not give a recording a heat score.

两个版块连续编号。先展示符合条件的前十名，再按热度展示其余已评分条目，其余条目排在后面，按首次收录时间（`indexed_at`）从新到旧排列。没有精确时间时用收录日期（`added`），时间相同时按条目 ID 降序排列。展示序号不参与热度计算。

## Top 10 eligibility · 热榜准入

After scoring and deduplicating, fill up to ten slots in score order. Each card needs a genuine preview of that entry and a verified count within two days of the snapshot date. Skip held URLs. Keep skipped entries in the compact list. The exported rank follows display order and the score stays unchanged. If fewer than ten qualify, show fewer cards.

按原公式计分、去重后，按分数依次选取最多十条。每条必须有该作品的真实预览图，最近一次核实互动数距热度快照日不超过两天。缺图、超过两天未核实或暂停展示的条目保留在普通列表，后续合格条目依次递补。导出的 rank 对应展示顺序，原分数不变。合格条目不足十条时不凑数。

Maintain [board holds](../data/board-holds.json) as a JSON object keyed by the exact catalog URL. Use `deleted` or `private` only on explicit confirmation, `missing` after repeated independent checks specific to the post, and `broken-preview` for a confirmed unusable preview. Login walls, QR prompts, rate limits and outages do not prove deletion. Remove the hold after verification and regenerate both pages. Never store credentials.

[暂停展示清单](../data/board-holds.json)以目录中的原始网址为键。明确删除或转私密时立即写入 `deleted` 或 `private`，多次独立核实仅该条失效时用 `missing`，预览图确认损坏时用 `broken-preview`。登录、扫码、限流或平台故障不算删帖。恢复核实后移除对应记录并重新生成双语首页。

## What the score measures · 分数含义

The board helps readers discover recent work. It combines public attention, recency and a bonus for verified open-source work. A high score says nothing about success rates, autonomy or safety. Videos link to creator reports. No independent replication is implied.

榜单帮助读者发现近期值得看的工作。分数综合了原帖或仓库受到的关注、发布时间和开源加分，不能用于判断任务成功率、自主性或安全性。视频来自作者，未作独立复现实验的背书。

- **X / rednote** — likes on the original post. / 原帖点赞，不累加搬运、引用和评论。
- **GitHub** — repository stars, with decay starting when the Skydive feature first became public. / 使用仓库 Star，从 Skydive 功能首次公开时开始衰减。
- **Others** — public likes if available. / 其他平台只使用可核实的公开点赞。
- **Scope / 范围** — Skydive and GPT-Ada projects, recordings, experiments and failures. Papers, prompts, scripted walkthroughs and related tools stay outside the rankings. Linked records share one slot per project, using the strongest entry. / 收录直接使用 Skydive 的项目、视频、实验和失败案例。同一项目多个关联记录只取最高分占一席。论文、提示词、背景工具和脚本演示不参与竞争。
- **Missing data / 缺失值** — an unavailable count is never recorded as zero. Items without a public count and publication date remain in the compact list. / 缺少可验证的发布日期或互动数时，保留在带缩略图的列表里，缺失数据不记作零。

## Formula · 公式

**X and rednote** give equal weight to the like count and the post’s percentile on its own platform. Doubling the size of the catalog no longer dilutes the count weight. **GitHub and other platforms** keep the previous five-observation adjustment.

**X 和小红书**各用一半权重衡量点赞数和站内相对排名。即使收录数量翻倍，点赞数的权重也保持不变。**GitHub 和其他平台**保留原来的五条等效样本调整。

| Source / 来源 | Half saturation K / 半饱和参数 | Count weight / 互动数权重 |
| --- | ---: | ---: |
| X | 100 likes | 50% |
| rednote / 小红书 | 200 likes | 50% |
| GitHub | 10 stars | 5 / (N + 5) |
| Others / 其他 | 200 likes | 5 / (N + 5) |

For each platform, **N** is the number of eligible observations, **n** is the interaction count, **L** counts lower observations and **E** counts ties including the record itself. At **n = K**, the count term reaches half strength.

在同一平台内，**N** 为有效记录数，**n** 为当前互动数，**L** 为互动数更低的记录数，**E** 为互动数相同的记录数（含自身）。**n = K** 时，互动数这一项达到一半分值。

```text
percentile = (L + E/2) / N
absolute   = n / (n + K)
signal     = (1 − weight) × percentile + weight × absolute   if n > 0
signal     = 0                                               if n = 0
age_hours  = elapsed hours from publication to snapshot
lag_days   = max(0, as_of − checked − 2)
base       = (20 + 80 × signal) × 2^(-(age_hours + 24 × lag_days)/168)
score      = base × open_source_factor
```

The half-life stays at **7 days (168 hours)**. At equal engagement, a post from 23:30 retains 99.59% of its score at 00:30. The snapshot uses `updated_at` and the original `published_at` with UTC offsets. For approximate times use `estimated_at`. If the first catalog timestamp bounds publication on the same day, an estimate can use the midpoint from midnight to that first sighting. A date alone defaults to noon UTC+8, capped at the snapshot time. A legacy snapshot without a timestamp uses noon. The discovery clock does not affect the score. Sort by unrounded score, younger age, then ID. Display one decimal place.

半衰期保持 **7 天（168 小时）**。互动不变时，23:30 发布的帖子到次日 00:30 仍保留 99.59% 的分数。按热度快照时间 `updated_at` 与原始发布时间 `published_at` 的实际时差计算，时间戳须带时区。相对时间推算值单独记为 `estimated_at`。若只能确认发布日且当天已收录，可用当天零点至首次收录时刻的中点估算。仅有日期时按东八区当天中午估算，最晚取快照时刻。缺少时刻的旧快照按中午计算。巡检计时牌不影响得分。按未舍入分数排序，同分优先较新作品，再按 ID 排序。页面显示一位小数。

### Open-source bonus · 开源加分

Verified open-source work receives a **1.10×** multiplier. All other work uses **1.00×**. Reviewers check the public implementation, an explicit open-source license for the code and instructions for running it. The [review log](../data/open-source.json) records the catalog ID, repository or branch, license, implementation path, instructions and date. Reviewers match the project URL or a standalone demo’s `links.code` and recheck changes to the code or license. A public GitHub URL alone does not qualify.

The same multiplier applies to the project and its linked demonstrations on any platform. Each candidate receives it once before rounding. Only the highest scoring entry represents the work. Stars and likes remain unchanged. A missing observation still earns no rank. The exported heat record includes `open_source_factor` when the bonus applies. The bonus can take a score above 100.

经核实的开源作品按 **1.10 倍**计分，其他作品按 **1.00 倍**计分。维护者核对公开的实现代码、适用于代码的开源许可证和运行说明，在[审核记录](../data/open-source.json)中登记条目 ID、仓库或分支、许可证、实现路径、运行文档与日期。项目按主链接匹配，独立演示按 `links.code` 匹配。代码或许可变化时需复核。仅提供 GitHub 链接不自动加分。

同一项目及其在各平台的关联演示适用相同系数。每条候选在舍入前只乘一次，整个项目只由最高分条目占一个席位。原始 Star 和点赞数保持不变，缺少互动快照时仍不参与排名。加分条目的导出数据在 `heat` 中包含 `open_source_factor`，最终得分可以超过 100。

## GitHub publication dates · GitHub 功能发布时间

Record the first public release of the Skydive integration in the [release log](../data/github-releases.json). Check the relevant branch, directory and earlier names. Pin the first commit that includes the integration, an actionable Skydive workflow or an independent recording. For a fork, look for its own contribution. An empty repository, an inherited history or a passing mention does not establish a release. Later edits, renames and new stars leave the clock unchanged.

在[发布时间记录](../data/github-releases.json)中登记 Skydive 功能首次公开的时间。检查对应分支、子目录和改名前的历史，固定到首次提供功能、可操作的 Skydive 指南或独立演示的提交。派生仓库按自身新增的功能核查。空仓库、继承的提交和只提到 Skydive 的内容均不算发布。后续修订、改名和 Star 变化不重置时间。

Use the first verified public push, branch creation, release or visibility event for the feature as `published_at`. If the public event is unavailable, use the first verifiable feature commit as `estimated_at`, bounded by the earliest possible public availability. Keep entries without evidence out of the ranking until reviewed. For push and branch events, match the GitHub repository activity ID, ref and commit to the timestamp. Times use UTC+8. The star count covers the whole repository, including stars earned before the integration.

优先将首次公开该功能的推送、分支创建、版本发布或转公开事件记为 `published_at`。缺少公开事件时，用最早可核实的功能提交时间估算，记为 `estimated_at`，且不能早于仓库可能公开的时间。无法核实的条目暂不计分。推送和分支事件需核对 GitHub 仓库活动编号、分支和提交。时间统一用东八区。Star 取全仓总数，包含发布 Skydive 功能前积累的 Star。

## New posts · 新帖收录

We check rednote and GitHub every 4 hours. A separate read-only X API check runs every 4 hours. Look for original Skydive robot experiments, including failed attempts. Check the author, original URL, media and related projects before adding a post. Skip reposts, speculation and duplicate demonstrations. Follow the [contribution guide](../CONTRIBUTING.md) for bilingual descriptions and previews.

每 4 小时查找小红书和 GitHub 的新内容。独立的 X API 只读巡检每 4 小时运行一次。核对原作者、原链、演示画面和项目关联，跳过转载、猜测和重复演示。按[投稿指南](../CONTRIBUTING.md)收录。新帖可先进入列表，待核对公开互动量后再参加热榜。

For a newly accepted X or rednote recording or trial, set `indexed_at` once, for example `"2026-12-15T18:10:28+08:00"`. Use the Beijing time of first inclusion and match the `added` date. Keep this time unchanged during edits, empty checks and count refreshes.

新收录的 X 或 rednote 演示与实验在 YAML 里填写一次 `indexed_at`，采用首次收录的北京时间，与 `added` 同日。空巡检、修订、单独新增 GitHub 项目及热度刷新均不改动新帖时间。

The clock shows when the last complete GitHub and rednote check finished. Save the start time from `python -m scripts.patrol plan`. Only after both sources are fully covered, run `python -m scripts.patrol stamp "$started" --x offline --rednote ok --github ok` and regenerate both homepages, even if no new posts qualify. Partial checks and standalone heat updates leave the clock unchanged.

计时牌显示最近一次完整核查 GitHub 和小红书的完成时间。两个来源都查完后，即使没有新增，也要更新计时牌并重新生成双语首页。巡检不完整或仅刷新热度时，保留原时间。

## Refresh · 维护

Cloud tasks collect leads. The local patrol verifies and deduplicates them. The daily engagement refresh runs at 10:00 Beijing time. Publish verified changes to main through host 119 and confirm that Catalog CI passes. Keep credentials and temporary readings out of the repository.

云端收集线索，本机核验并去重。每天北京时间 10 点刷新热度。核验通过的改动统一经 119 发布到 main，并确认 Catalog CI 通过。临时数据和登录信息不入库。

1. Run `python -m scripts.refresh plan` to list eligible IDs and canonical URLs. 生成分平台核对清单。
2. Pipe the plan to `python -m scripts.refresh github` for public GitHub stars. Review missing release records first. Use the exact catalog URL and supply only `stars` for GitHub. 对新项目先补核发布时间记录，按目录原链接提交 Star 数，发布时刻由记录提供。
3. Verify rednote likes by original post ID. For X, pipe the private reader’s metrics export to `python -m scripts.refresh x-snapshot` and repeat with `--write` after review. This offline command accepts a map of post IDs to `at` (Unix seconds), `likes` and optional `created_at` (required for first observation). It preserves the actual check date and skips older or same-day samples. Never commit the export or call the paid `x` command from this job. 小红书按原帖核对点赞。X 仅离线导入已收录帖的点赞快照，按采集日更新，不补请求，不把导入日当作核验日。
4. Save each source's verified counts as a temporary JSON object keyed by the exact catalog URL. For non-GitHub sources, include `published` for a new observation and `published_at` whenever the original time is available. For relative labels, use the midpoint of the displayed interval as `estimated_at`. 非 GitHub 新数据需填东八区发布日期，优先使用原帖时间。仅显示几小时前时取该区间中点并标作估算。排除编辑时间。Example input follows.

```json
{
  "https://x.com/author/status/123": {"likes": 8, "published": "2026-12-15", "published_at": "2026-12-15T23:30:00+08:00"}
}
```

5. Preview with `python -m scripts.refresh apply counts.json stars.json`, then repeat with `--write` to update the snapshot. For either job, run `python check.py --write`, `python check.py --strict`, `python -m unittest discover -s tests` and `git diff --check` before publishing. Skip empty commits. 发布前先预览并检查变更，无变化不提交。

The public snapshot stores the canonical URL, publication date and available timing, last successful check and one count per ID. The page date is the snapshot date, not a live feed. If refreshing a source fails, keep its original check date and count. After two days an additional age penalty applies. After 14 days without a successful check, remove it from the ranked pool until refreshed.

公开快照只保留原始链接、发布日期和可用时刻、最近成功核对日期和互动数。页面显示的是快照日期。刷新失败时保留旧计数与原检查日，超过两天后增加同等天数的衰减，超过 14 天暂时退出榜单，核对成功后自动恢复。

For a correction, [submit the original source](https://github.com/LambdaHumanoid/Awesome-Skydive-GPT-Ada-Robotics/issues/new?template=resource.yml). Maintainers verify counts, update the snapshot, run `python check.py --write`, then review the diff and run `python check.py --strict`. Never store cookies, signed links or account tokens. / 如需纠错请提交原始来源。维护者核对数据后更新快照并检查生成差异，禁止提交 Cookie、签名链接或登录凭据。
