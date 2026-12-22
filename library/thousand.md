# 我退掉这 20 美元，有用吗？ · Does my $20 matter?

[中文选题 21–33](cite.zh-CN.md#21) · [English drafts 21–33](cite.md#21) · [1,000 个原帖编号 / Post IDs](x-1000.csv) · [素材表 / Writer’s CSV](cite.csv) · [更正 / Corrections](../CONTRIBUTING.md)

**2026-12-20 UTC · 第二期。** [第 417 条](https://x.com/PavelVanchugov/status/2134428187987694077)问，自己取消一份 20 美元的订阅，能有什么影响？[第 537 条](https://x.com/Moyd_Flaywether/status/2134478767103820262)说自己正用 Claude 管着两个项目，想听一句大白话。

我们希望他们都能参与。继续使用 Claude 的人，最有机会说清一项工作原来能否完成，规则改变后又发生了什么。一个可复核的前后对照，能让 Anthropic 回答一个具体问题。认同某一项诉求的人，也可以[只选择那一项](../coalition/sign.md)。联署尚未开放。

**In brief.** We read the visible text of 1,000 distinct X posts from 968 handles. Each has a source URL and a distinct normalized text with no visible end cutoff. We found 35 examples asking for a summary or explanation. Sixty texts matched a cancellation term. Six explicitly named Claude and described a completed subscription cancellation without clearly dating it to an earlier period. No billing records were checked. These are selected replies and posts, including digressions and abuse. They cannot estimate customer losses or public opinion.

## 01

### 先给忙着干活的人两句话 · Two sentences for a working developer

**12 月 21 日更新。** [Opus 5.6 已经启用预训练研究拦截](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6#llm-pretraining-research)。模型再小也适用，触发后 Claude 应用提示并转给 Opus 5.5，API 开发者可选择回退。[原公告](https://www.anthropic.com/news/expanding-safeguards-ai-research)点名数据、分词器、架构、优化器和规模扩展。以下样本采自发布前。

**December 21 update.** Opus 5.6 now blocks specified LLM pretraining research at all scales. Claude apps notify users and switch to Opus 5.5. API developers can opt into fallback. This sample predates the release.

| 我在做什么 | 先问清楚什么 | 对应原帖和草稿 |
| --- | --- | --- |
| 管项目、做网站 | 普通项目管理没有被列为对象。请保留具体任务和有无提示的记录 | [两项在跑的项目](cite.zh-CN.md#21) · [两位开发者](cite.zh-CN.md#22) |
| 用少量客户数据从头训练模型 | 确认任务是否属于所列预训练研究，问清旧模型能完成多少 | [打印机的零件](cite.zh-CN.md#23) · [外部团队如何申请](cite.zh-CN.md#25) |
| 负责公司的订阅和续约 | 请供应商演示三个关键工作流并保留计费明细。HTTP 200 也可能是拒绝 | [谁签采购单](cite.zh-CN.md#29) · [API 可选的究竟是什么](cite.zh-CN.md#31) |
| 研究安全、做独立评估 | 同时跟踪研究是否停下、迁走或转往内部，以及误判由谁复核 | [研究者的三个去向](cite.zh-CN.md#24) · [申诉](cite.zh-CN.md#30) · [独立复核](cite.zh-CN.md#33) |

**35 条是逐条标出的例子。** [第 255 条](https://x.com/nikhilx22/status/2134358083971514607)问独立创业者受什么影响，[第 437 条](https://x.com/suburburban/status/2134435824393703426)要求两句话和几个要点，[第 625 条](https://x.com/KandaoMaster/status/2134516295580393598)追问公告第一句什么意思。这些例子包括直接请机器人总结、问术语含义和求解释影响的帖子。没有推断作者是否同意我们，也不声称穷尽了各语言的问法。

## 02

### 三个很容易写错的故事 · Three stories worth checking

1. **谁丢了客户？** [第 638 条](https://x.com/_ueaj/status/2134123901906993557)确实提到退订。作者退的是 ChatGPT，还担心为了继续研究又要订回去。[第 201 条](https://x.com/MichaelSWolman/status/2134335392703021197)才明确说退了 Claude Max。两位都没有提供可核实的账单。
2. **从什么时候开始算？** [Sam 的 X 帖](https://x.com/Sam_McCandlish/status/2134118897267728668)发于 12 月 19 日 02:49:29 UTC。[第 14 条](https://x.com/MiddleBrownie/status/2134233616154591354)发于 10:25:20 UTC，作者说过去一天放下开发去做替代工具。两帖相隔 7 小时 35 分 51 秒。不能把 24 小时都记到这条公告帖上，作者何时从其他渠道得知政策也未知。
3. **谁在说话？** [这条长回复](https://x.com/bot59751939/status/2134423420435837150)开头引用风险论证，随后反问它是否成立。来源卡在关键处截断。我们把它留在[引用指南](cite.zh-CN.md#32)作示范，未计入一千条。

Product, timing and quotation boundaries matter. One post names ChatGPT. A developer’s 24-hour account spans more time than had elapsed since Sam’s X post. A quoted safety argument is challenged in the next sentence. We opened the originals to check all three.

## 03

### 一千条里搜到 60 条，能说退了多少？ · Reading the verbs

在这 1,000 条的可见文字中，忽略大小写查找 `cancel`、`unsubscribe`、`退订`，每帖最多一次。逐条读完命中项，按主要动作归类。这个检索会漏掉其他语言和只说不续费的表述。首批检索还专门找过退订案例。

| CSV 标签 | 帖数 | 核对后能说的事实 |
| --- | ---: | --- |
| named | 6 | 明说已取消 Claude 订阅，未写明是更早的事。见第 201、219、442、690、739、747 条。个人已退、公司拟退只按个人已退记一条 |
| plan | 11 | 已取消订阅或某个方案，句中未直接点名 Claude。仅写方案名的也在此列 |
| past | 3 | 自述上周、十月或数月前就退了 |
| ongoing | 7 | 正在取消或当日办理，是否完成未知 |
| intent | 8 | 本人或团队考虑、决定或准备以后取消 |
| other | 25 | 其他产品、提问、号召、转述、对象不清，或只有取消一词 |
| **合计** | **60** | **帖数不能换算成订单、付费席位、收入或政策造成的净流失。** |

A post can refer to more than one account. Count it once. The six in `named` explicitly name Claude, eleven describe a plan without naming Claude, three refer to earlier periods, seven are in progress, eight express intent, and 25 are other or unclear. A single reviewer assigned these labels. Check the original wording before citing a case.

## 04

### 如何复核 · How to audit the sample

[下载编号索引](x-1000.csv)。每行的 `public_post_id` 带 `x-` 前缀，防止电子表格改变长整数。去掉前缀，按编号在 X 查找，例如[第 417 条](https://x.com/PavelVanchugov/status/2134428187987694077)。时间由[帖子编号](https://docs.x.com/fundamentals/x-ids)换算成 UTC，显示到秒。`cancel_review` 留空代表关键词未命中。`explain_example` 的 1 表示被选为求解释的例子。`also_opened_this_round` 的 1 表示本轮另行打开过 X 详情页。0 只表示未在该列标记。

- **第 1–734 条。** 围绕[公告对话](https://x.com/Sam_McCandlish/status/2134118897267728668)分时段查找回复，含嵌套讨论。从 1,125 个不同原帖编号中剔除末尾带截断标记的 260 条、规范化后不足五个字母或数字的 101 条、缺少原作者提及的 1 条、两个已知自动回复账号或需遮盖信息的 11 条，以及相同正文的 18 条。按此顺序只扣一次。
- **第 735–1,000 条。** 从[首批阅读](reading-report.md)的可见正文按原顺序补选。额外要求正文不少于 20 个字符，署名没有出现在上述 1,125 条里，且每个新增署名只取一条。重新展开旧来源卡，用署名和正文匹配原生 X 链接，复核 266 条均得到唯一编号。
- **对整组再检查。** 去掉开头回复对象与链接，解码网页实体，转小写并保留字母和数字用于比对。1,000 个不同编号、1,000 段不同规范化文字，968 个不同署名。123 段原样可见文字少于 20 个字符。发帖时间从 2026-12-19 02:51:46 到 2026-12-20 07:24:12 UTC。样本包括简短回应、跑题内容和粗口，未把图片内文字或生成摘要当作帖子正文。按编号与此前 174 条记录重合 11 条，不能把两批数字直接相加。
- **详情核对另计。** 本轮为写作单独打开了 30 条 X 原帖，其中 18 条在本表，另外 12 条因初读时截断而仅作延伸阅读。写作者素材库新增 30 条原帖引用。其余记录以 Grok 网页原生 X 来源卡可见文字为准，未见截断仍不能保证等同于帖子全文。原帖可能被编辑或删除。

The first 734 rows come from timed searches of the announcement conversation. We supplemented them with 266 earlier entries from other handles, matching author and visible text to native X links. All IDs and normalized texts are distinct. The first and last posts are dated December 19 and 20 UTC. Selection was deliberate and some windows were incomplete. We checked 30 original X pages separately, including 12 longer posts outside this index. Raw text stays out of this repository. Please flag a questionable label by row number and the original URL.

[参考原帖，挑一个题目](cite.zh-CN.md) · [English sourcebook](cite.md) · [方法和费用](x-monitoring.md) · [返回首页](../README.zh-CN.md)

## 05

### 有多少人反对这项政策？ · How many people object?

**2026-12-20 UTC**　我们能列出 **115 个不同 X 账号各一条有具体异议的帖子**。它们来自上面 1,000 条帖子、968 个账号的非随机样本。这是选例，不能用来计算反对率、受损人数、舆论变化或倡议支持人数。公告说该限制默认适用于全体用户。要判断谁会受影响，还得看具体任务以及回退后能否完成。[政策原文](https://www.anthropic.com/news/expanding-safeguards-ai-research) · [实际损失怎么核算](response-sample.md)

We can point to **115 posts from 115 different X handles** raising specific objections in this collection. This selection is neither a poll nor a measure of customer losses. We cannot infer a trend, a share of public opinion or a number of campaign supporters. Estimating harm requires evidence about specific tasks and the outcome after fallback.

| 争议点 / Main concern | 选例 / Examples | 读一条 / One example |
| --- | ---: | --- |
| 内外规则不同 / Internal exemption | 26 | [如果研究危险，为什么内部可以做？ / Why exempt the lab?](https://x.com/theartivator/status/2134370676249448522) |
| 竞争与权力集中 / Competition and control | 38 | [谁会掌握更多权力？ / Who gains power?](https://x.com/aus_bytes/status/2134199571480039483) |
| 研究与学习机会 / Research and learning | 29 | [3D 打印机的比喻 / The printer analogy](https://x.com/MichaelRoerade/status/2134393233748680857) |
| 限制的效果与产品代价 / Effectiveness and user costs | 22 | [担心误拦 / Concern about false positives](https://x.com/Victory_1919/status/2134521705771262217) |

**有两条自述值得继续核实。** [第 747 条](https://x.com/XiongChenyan/status/2134148604495647143)称已取消课题组全部 Claude 订阅。[第 597 条](https://x.com/DavidAdetola_/status/2134506466040324389)称公司原本计划年付，现在决定不转用 Claude。第二条是放弃购买计划。我们没有核对过账单，也没有把两个例子另加到 115 个账号上。

One author reported cancelling a research group’s Claude subscriptions (747). Another described dropping a proposed annual purchase (597). We did not verify invoices. These cases are not added to the 115 examples.

**同一批里也有支持者。** [第 807 条](https://x.com/replyallguy/status/2134184878270996725)认同降低危险能力扩散的努力。[第 720 条](https://x.com/Georgism/status/2134141291135213956)认为 Anthropic 无义务帮助竞争者。反过来，质疑内外区别的人也可能希望给内部加上相同限制。不能把他们都算成主张撤回的人。

**Other views in the sample** include support for reducing proliferation (807) and the argument that Anthropic owes competitors no assistance (720). Critics of the exemption might prefer stricter internal safeguards. Raising an objection does not imply support for withdrawal.

#### 复核选例 · Check the selection

重新逐条读过 1,000 条来源卡的可见正文，按文字含义选例。只选能辨认具体批评对象或理由的例子，包括反问、类比和讽刺。仅有辱骂、退订陈述、求解释或态度不清的不入选。每条只列一个主要争议点，署名忽略大小写后去重。前 734 条选入 72 条，后 266 条选入 43 条。余下的帖子没有被判为支持。选例由一次编辑复核完成，语境与讽刺可能误读，也没有逐条重新打开 X。若有误读，请按编号[提出更正](../CONTRIBUTING.md)。

We reread the visible text of the 1,000 source cards. We selected identifiable objections, including rhetorical questions, analogies and satire. We excluded bare insults, cancellation-only messages, requests for explanations and ambiguous reactions. One primary concern per example, one example per handle ignoring case. The two source groups contributed 72 and 43 examples. We did not code the rest as supporters. This is a single editorial review of the saved text. We did not reopen all originals, and context or irony can be misread.

下列数字对应[公开索引](x-1000.csv)的 `row` 列。查原帖的方法见第 04 节。Numbers refer to the row column of the index above. Section 04 explains how to check the original posts.

- 内外规则 / Exemption　`10 25 65 99 129 147 230 280 392 547 561 594 604 605 624 648 650 670 707 714 726 798 805 822 935 994`
- 竞争 / Competition　`1 53 54 59 61 133 143 187 223 247 302 304 338 373 377 386 469 531 627 632 633 676 699 733 753 758 765 779 791 843 850 853 869 884 924 929 950 975`
- 研究 / Research　`47 64 104 134 153 220 235 250 308 328 340 404 516 521 591 643 721 756 769 800 838 861 872 905 917 925 930 941 962`
- 产品与效果 / Effects　`68 158 234 362 471 476 570 597 612 666 755 783 784 796 797 871 886 919 932 937 943 979`
