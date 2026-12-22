# What can we count? · 到底有多少人受影响？

[中文首页](../README.zh-CN.md) · [English](../README.md) · [第一批原帖 / First reading](x-voices.md) · [提交更正 / Correct a record](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=evidence.yml)

**2026-12-20 UTC · 目前无法从公开数据估计实际受损人数。** [政策](https://www.anthropic.com/news/expanding-safeguards-ai-research)适用于当时预告的型号，即 12 月 21 日[发布的 Opus 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6#llm-pretraining-research)。实际暴露要看谁用该型号做了相关任务。损失还要看任务有没有被挡、旧模型能否完成，以及带来多少额外成本。[12 月经济指数](https://www.anthropic.com/research/economic-index-data-release-december-2026)的月度数据只到 2026 年 10 月，时间早于公告。

There is no defensible count of affected people here. Default coverage, actual exposure and a loss after fallback are three different things. Our evidence is about the public reaction. It cannot tell us how many customers lost access.

## Three sources, three different questions · 三组材料分别回答什么

| Source / 来源 | Posts / 帖数 | Accounts / 账号数 | Selection / 怎么选的 |
| --- | ---: | ---: | --- |
| [A · 观点与原帖](x-voices.md) | 27 | 21 | Purposive reading, including three November posts / 选取能说明争论的原帖，含 11 月三条 |
| B · Grok on X | 20 | 20 | Requested specific experiences, opposing views and primary links in Chinese and English / 见下方逐条链接，刻意寻找有行动的人 |
| [C · 公告回复序列](replies-2026-12-20.csv) | 100 | 97 | First 100 unique post IDs we saw in the Recent view / 打开“最近”后按看到的顺序取样 |
| **Combined / 合并去重** | **143** | **134** | B overlaps A twice and C twice. A and C do not overlap / B 与另两组各重合两帖，A、C 互不重合 |

We matched post IDs and compared account handles without regard to case at collection. Two accounts can belong to one person. An organization can share one account. Profiles and posts can change. The listed authors have not signed up by being cited.

按帖子编号与当时账号名分别去重，账号名忽略大小写。账号可能属于同一人，也可能由多人共用。**143 条里有提问、反驳、表情、以及授权倡议。134 个账号不等于 134 位受害者或盟友。**

## C · What the replies actually say · 先数一句话究竟承诺了什么

[原公告](https://x.com/Sam_McCandlish/status/2134118897267728668)下选择“最近”。排除公告本身和无帖子链接的项目。计入页面展示的有编号对话项，按首次出现顺序去重，保留只有图片、提问和不赞成我们立场的项。页面会插入新内容，顺序不严格按时间。帖子时间介于 05:29:54 和 05:55:59 UTC。不是随机抽样，也不保证是完整时段或全部一级回复。

We coded **only explicit cancellation language in the visible text**. The [CSV](replies-2026-12-20.csv) preserves order, a spreadsheet-safe X ID with an x- prefix, UTC time and one label. Look up the digits after x- as the public status ID. No private profiles, chat logs or inferred political views are recorded. We did not interpret text inside images. One reader coded the sample. A second review is still needed.

| Label | n | Rule / 判定 | Rows / 序号 |
| --- | ---: | --- | --- |
| completed | 2 | Author explicitly says they cancelled subscriptions, without dating it to long before the announcement / 明说已取消订阅，未明确说是很早以前 | [31](https://x.com/dfmarulanda/status/2134526135488692245), [81](https://x.com/FUTBonk/status/2134523003576910110) |
| ongoing | 3 | Says cancelling, completion unknown / 正在取消，未确认完成 | 19, 49, 52 |
| intent | 2 | Considering or expecting to cancel / 想退或预计会退 | 12, 62 |
| prior | 1 | Explicitly months earlier / 数月前已退 | 3 |
| unspecified | 1 | One word with no object or timing / 仅称已取消，缺对象与时间 | 7 |
| other | 91 | All remaining items, including calls for others to cancel, non-use, support and media-only posts / 其余含劝别人退订、表示不用、支持限制和纯图片等 | Remaining rows / 其余 |

第 31 条自称取消三份订阅，仍然只算一条自述。第 72 和 90 条来自同一账号，表达抵制与号召，不据此推断已办完退订。第 48 条觉得政策合理，同样保留。没有核实任何账单，不能用这两条自述推算退订率、营收损失或受影响人数。

One author reporting three subscriptions still contributes one post. Two self-reports neither establish two verified transactions nor support extrapolation to a population. We cannot infer a cause solely from the time of a reply.

## B · Check the search results · 用 Grok 找线索，回 X 核对

One private web query asked for 20 public links on the December 18 announcement, including work, courses, purchases, licensing and defenses, in English and Chinese. We checked the posts on X. Useful for discovery, poor for estimating prevalence. Several links cover the same license and the search did not yield a classroom case we could substantiate. The [course example](https://cs336.stanford.edu/spring2025/) comes from the syllabus.

一次网页检索得到 20 条链接，均能在 X 找到对应原帖。下表按返回顺序列出。搜索偏向有行动的案例，不能把这组里的退订自述混进上表计算。作者身份、星数、实际扣款和机构授权不据摘要认定。

| Posts / 原帖 | What we kept or corrected / 核对结论 |
| --- | --- |
| [01 · 公告](https://x.com/Sam_McCandlish/status/2134118897267728668) | Already in A / A 已收录 |
| [02 · Brian Cardarella](https://x.com/bcardarella/status/2134326255168237734) · [03 · bebu](https://x.com/bebuu_ai/status/2134521453962027315) | A license proposal and commentary. Consult the [actual text](https://github.com/the-shop/mitnc/blob/main/LICENSE) before evaluating permissions / 提议和转述，星标无法证明采用 |
| [04 · Matt Van Swol](https://x.com/mattvanswol/status/2134427782704709799) · [05 · Dana C](https://x.com/Dana_CRN/status/2134484633668428117) | Both mention cancellation. Dana also cites other concerns and product fit / 两则自述，后者明确列举多项动因 |
| [06 · Gavin Weinberg](https://x.com/gavinlweinberg/status/2134430555424919837) · [07 · Yuchen Jin](https://x.com/Yuchenj_UW/status/2134118258559361398) | A defense already in A and a summary of the scope / 支持限制的观点及范围解读，06 与 A 重合 |
| [08](https://x.com/sanzhijimo/status/2134527727663485137) · [09](https://x.com/shenniuge/status/2134525841694732601) · [10](https://x.com/sleepy0x13/status/2134527538894651800) | Three Chinese discussions of MITNC. No adoption count / 同一授权提案的三次讨论 |
| [11](https://x.com/gaoshanyoushui/status/2134527269062492416) · [12 · 15Frame](https://x.com/the15frame/status/2134527412935286785) · [13](https://x.com/HanshengAn/status/2134526235464323078) · [14](https://x.com/Smlay_ero/status/2134527688111271949) | 11 also in C. 12 asks where reading a paper crosses the line. The announcement promises visible blocks / 11 与 C 重合。12 提出读论文的边界问题，关于用户看不见切换的推测不能当新政事实 |
| [15](https://x.com/AudenAllcott/status/2134527600462811274) · [16](https://x.com/PhilippeHaddad9/status/2134516176747430050) · [17](https://x.com/rickydataa/status/2134458617902272899) | 15 describes an earlier cancellation and overlaps C. 16 reports cancellation. 17 proposes migration, completion unverified / 15 自述早已退订，与 C 重合。16 称已退。17 提议迁移，未证明迁移完成 |
| [18](https://x.com/MikeClementines/status/2134508394757140952) · [19](https://x.com/BrainInAVat2000/status/2134436379946021274) · [20](https://x.com/Timothy95022763/status/2134454087630651857) | Competing products, several concerns and a much earlier cancellation. No single-cause claim / 产品偏好、多个原因和很早之前的决定，不能都算作本次政策引发 |

## Count tasks before counting people · 怎样开始测量真实影响

1. 先登记一个团队允许公开的任务清单和成功条件。保留顺利完成的任务。提前确定观察期和可用型号。Pre-register a task list, success criteria, window and versions for one consenting team.
2. 逐项记录所选型号、可见的实际型号、是否切换、任务成功与否、可核实的额外耗时。看不出原因就写未知。Record routing, completion and extra time separately. Keep unknowns visible.
3. 按唯一任务记录首次观察，复测另列。报告任务总数、切换数、回退后完成数、仍未完成数和未知数。把前后测条件变化写清。Report unique tasks, switches, recoveries, remaining failures and unknowns. Keep retests separate.
4. 只有团队能在本地去重、说明总人数和使用条件时，才报告该团队内有多少人遇到问题。不同团队可能重叠，勿直接相加。Ask providers for aggregate, privacy-preserving counts of exposed users and outcomes. Never infer people from post counts.

[交一项实测 / Submit an observation](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=observation.yml) · [判分和纠错 / Methods](../CONTRIBUTING.md)
