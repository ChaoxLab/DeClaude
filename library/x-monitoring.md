# 追踪 X 上的政策争论 · X coverage tests

[实际样本 / Observed sample](response-sample.md) · [原帖 / Sources](x-voices.md) · [导入工具 / Offline importer](../tools/x_coverage.py) · [测试 / Tests](../tests/test_x_coverage.py)

## Review queue

**2026-12-21 UTC · [千帖分类](voices.zh-CN.md) · [Post index](voices.md)**

本地检查工具只读取已获授权的 X API v2 搜索导出。它不请求 X、不登录、不扣费、不自动发布。没有启动常驻进程。没有新增导出时，工具不会发现新帖。

将一组完整搜索结果按页写入同一个 `private/x-inbox/*.jsonl` 文件，每行一页，最后一页不带后续游标。每条至少要有原帖编号和带时区的发帖时间。请勿放入凭据。仓库根目录运行一次 `python3 tools/x_review_queue.py`，或自行指定 `--watch` 在前台每三小时检查一次，按 Ctrl+C 退出。

工具按[已分类编号](voices.csv)和本次进程已报告的编号去重，输出 UTC 小时、编号与待复核链接。未完结或格式错误的文件整份跳过，另报数量。重启会重新列出仍未归档的候选。复核者读原帖、检查语境与重复内容，再决定是否按新日期另建样本。不要直接改变原来 1,000 条的分母。

The [local queue](../tools/x_review_queue.py) only inspects authorized, complete X API v2 search exports in `private/x-inbox/*.jsonl`, one page per line and one search per file. Run `python3 tools/x_review_queue.py` once or add `--watch` to repeat every three hours in the foreground. It never contacts X or publishes results. It skips partial files, excludes the reviewed IDs and suppresses duplicates within a run. Review each candidate before adding a separately dated batch. No live feed or scheduler is active.

## 公开帖怎样计费？ · What is billed?

**本轮采用 Grok 网页的原生 X 来源卡，再点开重点原帖核对。** 最新结果见[一千条不同原帖的阅读报告](thousand.md)、[编号索引](x-1000.csv)与[可引用选题](cite.zh-CN.md)。[第一期报告](reading-report.md)保留前期文字去重口径。免费检索在部分时间段触发限流，后来提示周额度用完。补配链接只读已有的来源卡。本轮没有充值、付费调用或定时监控。网页有使用上限，检索结果不保证完备。

- 在 [X 网页正常浏览和搜索](https://help.x.com/en/using-x/x-search)，用户不会因为看一条公开帖就收到开发者接口的逐条账单。网页的使用上限、筛选和订阅机制各自适用。X 对[非 API 自动化](https://help.x.com/en/rules-and-policies/x-automation)有限制。
- [X API 价格](https://docs.x.com/x-api/getting-started/pricing)按开发者请求返回的资源算。普通公开帖也算。只读帖子时每 100 条约 0.50 美元，1,000 条约 5 美元，0.05 美元约够 10 条。按量读帖与作者是否设置订阅付费无关。
- [Grok 网页免费档](https://docs.grok.com/x-subscription/pricing)可在额度内做检索。[Grok 开发者 X Search](https://docs.grok.com/developers/tools/x-search)按每千条取回的帖子 5 美元，另计模型和可能的资料读取。按返回的引用数推算成本会漏掉检索中读过的候选帖。
- [近期计数端点](https://docs.x.com/x-api/posts/get-count-of-recent-posts)可以便宜地查量，10 次计数共 0.05 美元，但不含正文。

## 早期离线测试记录 · Earlier offline tests only

下文是实际阅读前的技术验证和当时的候选方案。测试量从未计入[真实阅读报告](reading-report.md)。此前仅有 143 条不同帖子的样本。

**Offline only.** We replayed 100 previously recorded IDs. The 1,000 and 10,000 row trials below use synthetic search responses. No new posts were read. No evidence about sentiment, losses or endorsements comes from these trials.

### 模拟结果

| 数据来源 | 输入行数 | 页数 | 不同编号 | 验证内容 |
| --- | ---: | ---: | ---: | --- |
| [历史编号及时间](replies-2026-12-20.csv) | 100 | 1 | 100 | 同批再导入，新增 0 |
| 合成，10% 重复 | 1,000 | 10 | 900 | 识别 100 行重复 |
| 合成，10% 重复 | 10,000 | 100 | 9,000 | 识别 1,000 行重复 |
| 合成，编号均不同 | 1,000 | 10 | 1,000 | 第 5 页关闭，重启后新增 500，再跑新增 0 |
| 合成，编号均不同 | 10,000 | 100 | 10,000 | 第 50 页关闭，重启后新增 5,000，再跑新增 0 |

一万行含一成重复时，离一万条独立帖子还差一千条。若目标是有用的亲历陈述，还要扣掉离题内容、重复引用、传闻和单纯表态。真实命中率、实时接口吞吐、分页完整性和人工审阅速度都没有测过。

### 最初的分组设想

以 [Sam McCandlish 的原帖](https://x.com/Sam_McCandlish/status/2134118897267728668)为第一组入口。固定 UTC 起止时间，记录原始查询和每次窗口。用 [X 检索运算符](https://docs.x.com/x-api/posts/search/integrate/operators)分开找三组，排除直接转发。下列配额是为了照顾不同说话场合而提出的起点，无法代表全平台比例。

| 候选来源 | 千条 / 万条初始配额 | 重点检查 |
| --- | ---: | --- |
| 原线程及回复 | 400 / 4,000 | 原作者的补充、追问与反例 |
| 引用原帖的独立发言 | 300 / 3,000 | 不同社群为何支持或反对限制 |
| 中英文关键词与许可倡议 | 300 / 3,000 | 没有引用原帖的课堂、实验、付费和授权经历 |

按小时或日期切窗，给低流量时段留名额。短缺时公布实数和缺口。各组可能命中同一帖，合并按编号去重。工具只留编号和 UTC 小时等核对信息。观点归类另行核对有权阅读的原文。区分已发生、计划、观点、反证与无关，每个归类说明出处。把首次出现的新场景、有证据的实际决定、可复核反例和厂商答复列在报告前面。一个帖子仅仅提到政策，不能说明作者支持哪项，更不能转作联署。

### 初次技术验证的限制

- 现在可以人工查看公开帖子，沿原帖、引用、独立关键词三个入口找不同经历，优先补充证据稀少的类别。保留链接，注明检索日期和选择方法。此前 Grok 网页检索得到的 20 条已包含在 143 条内。普通注册账号尚未证明能稳定批量导出。
- 也可对具备使用权的导出离线去重。本次在 GitHub、Hugging Face 和公开搜索中未找到能核清来源、覆盖本次公告且可直接复用的千条专题数据集。外部资料必须先确认时间、查询、来源、授权和是否含重复。
- 初次连接检查仅访问了 X 的公开 OAuth 资源说明，返回 HTTP 200。没有进行 MCP 登录、API 搜索、计数或付费调用。没有使用浏览器自动化采集、转交 Cookie 或批量操作账号。参见 [X 自动化规则](https://help.x.com/en/rules-and-policies/x-automation)和[开发者政策](https://docs.x.com/developer-terms/policy)。

## 接入选择与费用

**优先采用官方结构化检索。** 将来有明确预算和开发者只读权限时，用 [XDK Python](https://github.com/xdevplatform/xdk-python) 和[近期搜索示例](https://github.com/xdevplatform/samples/blob/main/python/posts/search_recent.py)固定参数并保留分页顺序。SDK 为 MIT 许可，按版本核对接口。HTTP 导出也可采用同一响应格式，便于替换。旧版 [twarc](https://github.com/DocNow/twarc) 的归档流程可供参考，不依赖其当前服务可用性。

**按需核查可用官方 MCP。** [X 官方说明](https://docs.x.com/tools/mcp)给出只读连接 `https://api.x.com/mcp?read_only=true`。官方开源工具 [xurl](https://github.com/xdevplatform/xurl) 提供 `xurl mcp` 桥接，使用 [MIT 许可](https://github.com/xdevplatform/xurl/blob/main/LICENSE)。托管服务与开源客户端分开计费考量，文档专用 MCP 只查文档。只读限制操作范围，仍可能产生资源费。不要向聊天、Issue 或项目文件提供密钥。

**预算示例。** [计费表](https://docs.x.com/x-api/getting-started/pricing)在核查日列出每个计费帖子资源 0.005 美元。[近七天计数](https://docs.x.com/x-api/posts/get-count-of-recent-posts)每请求 0.005 美元，若三组各查一次，共 0.015 美元，返回数量，不含正文。全历史计数每次 0.01 美元。将来若获准，先估计量级再抽样。三组计数有重叠，不能直接相加。

[近期搜索](https://docs.x.com/x-api/posts/search-recent-posts)每页最多 100 条。在每页填满、只计帖子资源、没有额外读取的假设下，1,000 和 10,000 个计费资源分别约 5 和 50 美元，至少 10 和 100 页。额外资源、计数、跨日重读等另算。X 对 UTC 自然日内同一资源的去重有例外。实际价格、额度及[速率](https://docs.x.com/x-api/fundamentals/rate-limits)在接入时再核。以上均为估算，未执行。

## 复现与导入

在仓库根目录使用 Python 3.9 或更新版本。只用标准库。这些命令不会连接 X。

```sh
python3 tools/x_coverage.py plan
python3 tools/x_coverage.py replay
python3 tools/x_coverage.py simulate 1000
python3 tools/x_coverage.py simulate 10000
python3 -B -m unittest discover -s tests -v
```

`plan` 仅打印三组查询、页大小和字段。模拟和旧编号回放使用内存数据库。完整无重复的中断恢复测试使用临时文件。另有独立命令行读写测试，逐次用半份、整份、同一整份导出核对增量。

**如已有获准使用的本地导出**，每行写一页原始 X API v2 搜索响应，保留从第一页开始的顺序。每条需有[字符串编号](https://docs.x.com/fundamentals/x-ids)和含时区的 `created_at`，每页需有 `meta.result_count`，有下一页则保留 `meta.next_token`。每个查询和时间窗取独立名称。原文件留在受限目录，勿提交。

```sh
python3 tools/x_coverage.py import-pages thread_20261218 /path/to/authorized.jsonl --hourly
```

工具在 Git 已忽略的 `private/x-coverage.sqlite3` 中保存编号、UTC 小时、页次、摘要及统计，不保存正文、账号信息或原始游标。各窗口共用一个去重库。`new_rows` 表示新处理的行，`added` 表示新增编号，`unique_in_db` 与小时统计覆盖整个库。关停后从第一页重放同一导出。已保存页面的编号、小时或游标发生变化，或同一编号出现冲突的小时，都会报错。已完成的页保留。

**局限。** `more_available` 只反映末页是否有下一页标记。响应本身无法证明上游请求确实接续了正确游标，漏掉中间一页也可能未被发现。真实采集仍须核查导出日志和时间窗。这里仅自建离线导入与复核所需的最小部分，方便同时检查跨查询重复、导出变化和增量。若官方工具能直接给出这些记录即可替换。
