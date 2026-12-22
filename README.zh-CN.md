# Freedom to Research · 研究自由

**捍卫研究自由。反对以安全之名打压竞争。**

由[吴超](FOUNDER.zh-CN.md)发起的独立倡议 · [English](README.md) · [参与讨论](#发出你的声音)

## 第一场行动 · #DeClaude

对 Anthropic 来说，别人做出比 Claude 更好的 AI，可能是一种威胁。<br>**对人类来说，那恰恰是进步。**

> **请不要把一家公司的<ins>竞争风险</ins>，包装成全人类的<ins>安全风险</ins>。**

2026 年 12 月 21 日，Anthropic [发布了 Opus 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)。三天前[宣布的预训练研究限制](https://www.anthropic.com/news/expanding-safeguards-ai-research)已经生效。

Anthropic 可以用内部模型研发下一代 Claude。你付费使用 Claude，选了 Opus 5.6，想改进优化器，让手头的一张显卡也能训练小模型。一旦在应用里触发这条规则，**接手的却是 [Opus 5.5](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=14)**。

同样选了 Opus 5.6，触发生物学研究限制时，会直接退到 **[Opus 5](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=13)**。触发网络安全限制时，会直接退到 **[Opus 4.8](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=12)**。

Anthropic 名字里的 PBC 意为公益公司（Public Benefit Corporation）。它把[人类的长远利益](https://www.anthropic.com/company)写进了自己的宗旨。

**Anthropic，你们所说的保护人类，是否也包括保护人类超越你们的自由？**

## 我们反对哪四件事？

前三项涉及模型能力和研究权限，第四项来自既有合同。**[只反对其中一项？来留言 ↓](#发出你的声音)**

**① 一刀切。** Opus 5.6 默认拦截涉及[预训练数据、分词器、架构、优化器和规模扩展](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6#llm-pretraining-research)的大语言模型预训练研究，<ins>小模型也不例外</ins>。在 Claude 应用里，系统会提示并自动转给 Opus 5.5。[API 开发者可选择是否启用回退](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/fallback-models)。

**② 信息不对称。** Sonnet 5.6 没有这道预训练拦截。Anthropic 同时披露，它[在训练两个 5.6 版本时都做了调整](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6#llm-pretraining-research)，目的是让它们在预训练研究、AI 架构和计算内核开发方面的能力不显著超过 Opus 5.5。你可能一次拒答都没遇到，却已经拿到了能力受限的工具。付年费之前，你能看见这些差别吗？

**③ 双重标准？** Anthropic 说，[内部研究模型不受上述两项限制](https://www.anthropic.com/news/expanding-safeguards-ai-research)，因为它能保密、测试和叫停项目。**周五你在 Anthropic，周一回到大学。同一个课题，同等的防护。交回工牌的那一刻，哪一种风险增加了？**

**④ 竞争壁垒。** [消费者条款第 3 节](https://www.anthropic.com/legal/consumer-terms)和[商业条款 D.4](https://www.anthropic.com/legal/commercial-terms)分别限制利用服务开发竞争产品。一个学生今天做开源研究，明天拿它创业。到底从哪一步开始，他需要停用自己一直付费的工具？

[逐项核对政策范围、内部管控与合同例外 →](GUIDE.zh-CN.md#四项争议的原文和边界)

## 当下，谁会受影响？

**越是靠一份订阅撑起研究的人，越难负担换工具的成本。** 大公司可以多买一套服务。一所经费紧张的学校要为全班买第二份订阅，就得从别处省下这笔钱。哪怕你一辈子都不训练模型，你也可能是那个少上了一堂实验课的学生。

据 Anthropic 估计，在 Claude 和 Claude Code 的测试会话中，[触发这道预训练拦截的不到 0.1%](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6#llm-pretraining-research)。**如果只看预训练研究者，有多少人能用自己选的型号把工作做完？** 请 Anthropic 公布这个数字。

[@ivanainai 在发布当天质疑](https://x.com/ivanainai/status/2135157017677299883)，模型有时会给自己加上用户从没要求过的限制。Anthropic 在[系统卡第 102 页](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=102)记录了这种现象。**即使任务本身没有危险，Opus 5.6 有时也会擅自缩小范围，甚至拒绝执行，用户却未必知情。** [这和切换型号有什么区别？](GUIDE.zh-CN.md#看见切换和没看见切换)

<details>
<summary>展开看十二种可能受影响的工作，涵盖教学、科研、开源和创业</summary>

以下场景根据公告和条款推演，本倡议尚未在 Opus 5.6 上逐项实测。

### 读书、自学和教课的人

- **自学者和转行工程师**　看懂分词原理之后，你想设计一个更适合母语的分词器。第一步还在读教材，第二步已经碰到公告点名的研究。没有导师，谁帮你检查第一个实验？
- **本科生和研究生**　毕业设计要比较两种小模型架构。只剩一周机时，如果换助手后得重查实验代码，你可能只能删掉一组对照，连论文能回答的问题也跟着变小。
- **老师、助教和课程作者**　斯坦福 CS336 的一份课规允许问概念，禁止让 AI 代做作业。如果学生连课堂允许的提问也遇到回退，助教得先复测，才知道学生和老师看到的答案为何不同。
- **经费有限的学校和公共实验室**　全班共用一套工具。关键实验若要再买一种服务，预算能否覆盖全班？不能的话，有些学生就得自费买第二份订阅，也有人只能放弃这次实验。

### 做研究和独立核查的人

- **大学研究者和语料库团队**　你想验证删去重复文本是否真能省下训练成本。这涉及预训练数据。若筛选代码需要重审，已经预约的算力可能先到期。
- **审稿人和独立安全评估者**　读懂一张图，和亲手改变预训练数据配比、重做实验，是两回事。后一步若做不完，你只能在报告里写下“这一项我们未能独立核实”。
- **语言社区和公益团队**　你们凑齐了方言语料和志愿者。如果要换工具才能继续改分词器，项目延期的这段时间里，学校和小商户还要按原先的价格处理每一份材料。
- **开源模型作者和硬件工程师**　你们研究怎样改进优化器，让训练装得进一张普通显卡。如果为此换工具拖慢了发布，已经有显卡的贡献者还得租机器，或者继续等。

### 你要交付产品，还要发工资

- **独立开发者和外包团队**　你给客户报了固定价，预算只够试两次。研究怎样用更少的数据达到目标时，如果要换工具重算预算，多出来的工时就从你的收入里扣。
- **做模型的创业者**　投资人想先看原型。你却得先查清开源实验走向商业产品时，哪一步会碰到竞争条款。大公司可以让法务查合同，工程师照常写代码。两个人的公司，停下来查合同的可能就是写代码的那个人。
- **做分布式训练和算力共享的团队**　你可以写调度程序。但要用好志愿者只能分享一晚的算力，可能得改优化器。如果实验拖到下个月，今晚能用的算力到时还有吗？
- **工具开发商和采购负责人**　你向客户承诺用指定型号处理任务。遇到拦截，要么中断，要么明确告知切换、重测质量、核对费用。客户来找的是你，合同也是你签的。

</details>

普通网站开发、小说创作和一般文献阅读都没有列入这项预训练限制。[查看十五个场景与误拦复测方法](GUIDE.zh-CN.md#十五种工作场景)

## 如果这套规则成为行业惯例

**一家公司的 AI 可以突飞猛进，全人类的 AI 研究却可能越来越慢。** Anthropic 开了一个危险的先例。它能用自己的最新模型研发下一代 Claude，大学实验室攻克同一道难题时，却可能被转回上一代。

### 一、AI 进步放缓，地区差距扩大

**人类文明之所以能够进步，正是因为每一代领先者，都可以被后来者超越。** 研究门槛越高，欠发达地区就越难培养自己的研究者。他们错过一次实验，全世界就可能错过一次发现。

2021 年，志愿者和协作者凑了 91 台设备，研究团队又补了 16 个云端实例，用八天训练出了[孟加拉语模型 sahajBERT](FOUNDER.zh-CN.md)。他们把方法写进论文，让其他语言社区也能借鉴。

### 二、自由竞争受阻，技术优势演变为垄断

**一个市场可以有十家公司供你选择，却容不下第十一家。** 让今天的赢家决定后来者能用什么工具追赶它，竞争就失去了公平。最有实力挑战 Anthropic 的大公司，也许最不需要 Claude。最依赖一份订阅的，往往是还在做第一个原型的小团队。

假设改进优化器能把一次训练所需的显卡从 100 张减到 50 张。大公司可以同时做两次实验，小团队终于能做第一次。预训练优化器研究，恰好就在 [Anthropic 的限制清单](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6#llm-pretraining-research)上。

### 三、算力变成权力，安全变成教条

**谁掌握算力，谁就掌握权力。** 一旦大学和企业都离不开同一种研究工具，卖工具的人改一条规则，就能改掉别人的课表、预算和研究方向。

Anthropic 以安全为由给外部研究设限，自己的内部模型却享有豁免。外部团队如果同样能保密、测试和叫停项目，能否获得同样的研究条件？

**如果一家公司的安全判断不容外人质疑，安全就成了类宗教的信条。凭借手里的算力让所有人服从这套信条，就是极权逻辑。**

**Anthropic，如果你们判断错了，谁有权推翻你们的决定？**

### 四、一家公司的限制，变成一代人的自我审查

一家厂商设限，你还可以换一家。一旦同行纷纷效仿，**今天还在按课题挑工具的研究者，明天就得按工具的禁忌挑课题。**

《1984》里的“新话”靠删减词汇限制思想。想象一位老师担心学生做到一半被拦，备课时删掉了半句话。

> 请找出这个模型的缺点<del>，再做一个比它更好的模型</del>。

第二年，助教沿用这份作业。再过几年，学生也当了老师。

**课堂上没有出现一次拒答。那道题已经没人问了。**

[读《提问之前，先审查自己》及原始出处，含刘胜与、Cheema 和 Sacks 的不同追问 →](library/lines.zh-CN.md)

## 已经有哪些反对的声音？

### 研究者和企业负责人在质疑什么？

**[杨立昆（Yann LeCun）](https://officechai.com/ai/declaude-anthropic/)** 写下了“Time to declaude”。Hugging Face 联合创始人 **[Clément Delangue](https://x.com/ClementDelangue/status/2134178008927748568)** 则从安全本身提出异议。把极大的能力集中到更少的人手里，世界真的会更安全吗？

Epic Games 创始人 **[Tim Sweeney](https://x.com/TimSweeneyEpic/status/2134425356446601227)** 换了个行业问同一个问题。假如 Epic 禁止开发者用虚幻引擎做出跟 Epic 竞争的产品，开发者会接受吗？

研究者 **[Nathan Lambert](https://www.interconnects.ai/p/anthropics-guardrails-against-open)** 在文章里追问 Anthropic，一家实验室能独自解决 AI 安全问题吗？对外部研究的限制越多，谁还能独立发现内部研究者漏掉的危险？

**[David Sacks](https://x.com/DavidSacks/status/2134348402674766170)** 把矛头指向“竞争”这个词。如果先把竞争本身定义为安全问题，今后每一项削弱竞争的措施，岂不都能算成安全措施？

### 付钱的人已经做了什么？

“我取消了自己的 Claude Max 订阅，也打算把公司的退掉。” [@BitcoinMaxed](https://x.com/BitcoinMaxed/status/2134438105490784378)

“我把课题组所有的 Claude 订阅都取消了。” [@XiongChenyan](https://x.com/XiongChenyan/status/2134148604495647143)

“我刚花了六个小时，把自己的 Skills 迁到 Astra 和其他模型上。” [@2023Why](https://x.com/2023Why/status/2134501943737528476)

以上为原帖自述的译文。个人已退和公司准备退，是两件事。我们没有核对账单或工时。

<details>
<summary>再看三位发帖人的追问、115 个异议样本和支持限制的理由</summary>

- [@daidailoh](https://x.com/daidailoh/status/2134388199824802143) 既替客户从头训练模型，也研究如何让预训练少用些数据。
- [@thami_tsa](https://x.com/thami_tsa/status/2134229036888944857) 试了祖鲁语里表示感谢的一个词，Qwen3-8B 把它拆成五个词元。他追问，要是想给一个很小的祖鲁语模型设计分词器呢？
- [@daddaaff](https://x.com/daddaaff/status/2134406136317296986) 把回退的逻辑倒了过来。既然你让我用旧版 Claude，假如我也只给你用旧版代码库，你会接受吗？

在 968 个账号的 1,000 条帖子中，我们另选出 [115 个账号的具体异议，也保留了支持限制的声音](library/thousand.md#05)。这组样本无法估算总体反对率或受损人数。

</details>

### 已经有人把反对变成了行动

- **退订与迁移。** [Guillaume Verdon](https://officechai.com/ai/declaude-anthropic/) 用了 #DeClaude，[Emad Mostaque](https://officechai.com/ai/declaude-anthropic/) 发起退订意向调查。[Dump Claude](https://dumpclaude.com/) 开设了用户自报的退订记录页。
- **许可。** [Thomas Wolf](https://officechai.com/ai/hugging-face-co-founder-thomas-wolf-moots-open-source-license-that-excludes-anthropic-employees-after-company-says-itll-restrict-ai-training-capabilities-for-users-in-new-models/) 提出限制 Anthropic 使用代码的思路。The Shop 发布了 [MIT + NO CLAUDE](https://github.com/the-shop/mitnc)，已有推理项目和研究项目采用。
- **站长行动。** [@MaxForAI 转述了 V2EX 开发者的倡议](https://x.com/MaxForAI/status/2135128689524478393)，呼吁站长拒绝 Claude 抓取。如果你是站长，可以决定是否[允许 ClaudeBot 抓取内容用于训练](actions/README.md#05)。[搜索和用户主动访问另有设置](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)。
- **互助。** Freedom to Research 提出 **[DeClaude Challenge](actions/switch.zh-CN.md#declaude-challenge)**。你说出最怕中断的一步，换过工具的人留下方法，再请另一个人从头做一次。

**在 Opus 5.6 发布前，我们读了 [1,000 条 X 帖子](library/voices.zh-CN.md)。** 211 条提出异议（21.1%），6 条支持或为限制辩护（0.6%），3 条有条件或褒贬并存（0.3%）。另有 94 条提问或转述（9.4%），686 条缺少上下文、离题或无法判断（68.6%）。

这批帖子来自 968 个账号，取自有选择的检索，包含重复发言者。**这些比例只描述这批帖子，不能推算全网反对率、退订量或支持本倡议的人数。**

[查阅 11 位人物的发言来源、千帖分类、原帖链接和不同意见 →](library/voices.zh-CN.md)

## 现在就做一件事

如果明天不用 Claude，你哪一步工作会停？从这一步开始。以下工具是候选，先用公开样例测试，再决定是否迁移。

1. **自己付钱，先找替代，再决定是否续费。** 读论文试 ChatGPT 或 Gemini，写代码试 Codex 或 Aider，想在本机运行就试 Ollama 配合 Qwen。试过最重要的任务后，若决定不再付费，就从原渠道[关掉自动续费](actions/switch.zh-CN.md#个人订阅)。可以这样写退订理由，“我为＿＿付费。因为＿＿，我决定不再续费。如果恢复＿＿，我会重新考虑。”
2. **你签采购单，先别扩席。** 让现有供应商和一家备选供应商跑同一个公开任务。对照实际型号、账单、误拦复核期限和数据去向。验收不过，先暂停加购。
3. **还离不开它，参加 DeClaude Challenge。** 写出卡住的那一步。已经换过的人，请留下操作步骤、花费和做不到的事。让另一个人照着做完，你就帮他省下了摸索的时间。[看六类任务和迁移记录单](actions/switch.zh-CN.md#declaude-challenge)
4. **维护基础设施，给用户第二个选择。** 网关可以试 LiteLLM，SDK 和插件可以开放服务地址。让一个从未注册过 Anthropic 的人照着你的文档跑通第一个示例。[拿走改动清单](actions/switch.zh-CN.md#让项目在没有-claude-时也能运行)
5. **你有权决定下一版许可，评估 MIT + NO CLAUDE。** [The Shop](https://github.com/the-shop/mitnc) 已给出文本，[1CatRT](https://github.com/1CatAI/1CatRT/blob/main/ANNOUNCEMENT.md) 和 [Code as Pixels](https://github.com/Hongyang-Du/code_as_pixels/blob/main/LICENSE) 已采用。MITNC 限制 Anthropic 等指定主体使用作品，独立开发者仍可为自己的项目使用 Claude Code。它属于源码可见许可，不符合 OSI 开源定义。[先核对权属和采用条件](actions/switch.zh-CN.md#维护者怎样回应)
6. **你遇到过拦截，留下一份[能复核的记录](CONTRIBUTING.md#提交一次观察)。** 写明日期、任务、所选和实际型号、提示、费用。向客服索取规则依据与复核期限。原件自己留，分享前脱敏。
7. **你有同学、同事或同行，找一个人一起测。** 从[公开题库](checks/questions.csv)挑三道题，两个人各用一个模型。把六次结果放在一起，包括完全答对的。规则变了再测一遍。
8. **你愿意发声，追问一条规则。** 从[十句追问](GUIDE.zh-CN.md#十句追问)或[33 个有出处的选题](library/cite.zh-CN.md)里挑一个。写自己的经历，附原文，说清希望改什么。用同一个标签 **#DeClaude**。

## 发出你的声音

**哪怕你明天还得用 Claude，今天也有权站出来反对。**

> **[选择立场或留言 →](https://github.com/ChaoxLab/FreedomToResearch/discussions/1)**
>
> 关于①预训练研究限制，请在 **Add a comment** 里选一项留言。**A** 按具体风险限制，**B** 保留原方案，**C** 还没决定。
>
> 你也可以直接写“我反对②和③”或“四项都反对”，再说一句希望怎么改。账号和留言公开，留言不计作联署。

### 发一条帖，或回一句话

以下是给 X 和其他社媒的草稿。挑一句，把它改成你的话。

**发帖**

```text
Anthropic 有权争第一。人类没有义务帮它保住第一。
同一个人，同一个课题，同等防护。
交回工牌的那一刻，哪种风险增加了？
请公开标准，让外部团队也能申请。


Freedom to Research · #DeClaude
https://github.com/ChaoxLab/FreedomToResearch
```

**跟帖**

```text
如果明天不用 Claude，
你哪一步工作会停？
把卡住的那一步写出来。
已经换过工具的人，能不能把方法
留给下一个人？

Freedom to Research · #DeClaude
https://github.com/ChaoxLab/FreedomToResearch
```

## 怎样才算赢？

一个人能否使用最先进的人工智能开展研究，应该取决于这项研究的实际风险和他采取的安全措施。无论他是谁、在哪里工作、会不会成为 AI 公司的竞争对手，都应该适用同一套公开规则。

当 Anthropic 修改规则，让一项原本会被拦截的正常研究重新用上研究者选择的模型，并且其他人在同等条件下也能重复验证，这场行动就有了第一个成果。

**当任何一个人都有机会借助今天最先进的人工智能，创造出明天更先进的人工智能，我们才算真正赢了。**

**Opus 5.6 已经上线，请 Anthropic 回答三个问题。** 学生问[课堂允许的概念题](coalition/classroom.md)、审稿人[核查一篇公开论文](checks/01-figure-5.md)、独立开发者给小模型改分词器，哪一步会切换型号？谁能复核误判？多久能得到答复？

### 请 Anthropic 拿出证据

Anthropic 担心，小实验发现的算法也可能迅速扩散。它也把自己的一次大型预训练[推迟了至少六周](https://www.anthropic.com/dec-2026-aird-risk-update#page=20)，同时继续小规模研发。我们承认这个风险，也要求把限制带来的代价算进去。

1. **安全收益。** 同一道题，全面拦截比有监督的准入多防住了什么危险？
2. **误伤代价。** 被拦下的正常研究，有多少换回旧版就能完成？剩下的人多花了多少时间和钱？
3. **同等条件。** 外部团队也能保密、测试和叫停项目时，能否申请同等能力？谁有权纠正一次错误拒绝？

**如果真正慢下来的是那些刚有机会入场的人，你怎样证明世界因此更安全了？**

[核对风险报告、内部限制和其他厂商的不同做法](GUIDE.zh-CN.md#安全理由和竞争后果)

### 把承诺写进产品

写清规则之后，还要让外面的人亲手检验。我们要求 Anthropic 带头做到四件事。

- **按风险划线。** 撤回跨规模的默认限制，说明哪些具体行为会被拦、依据是什么。让课堂、公开论文复核和低风险小实验有可验证的通道。
- **让买家明明白白地选。** 付款前列出每个版本的能力差异。发生回退时标明型号和费用。个人能申请复核，拿到理由、期限和错误收费的补救。
- **让外部团队有资格挑战你。** 公布同等防护下的申请标准。收窄竞争条款，举例写清独立研究、开源发布和商业开发各自的边界。
- **把安全承诺交给外人检验。** 让独立评估者检查拦住了多少危险工作，误伤了多少正常研究，回退解决了多少问题。允许他们公布异议，并给出下次复审日期。

[查看发布前拟写的公开信与五项诉求](letters/01-anthropic.md)　·　公开信尚未寄出，正式联署尚未开放。

**有一天，你因为 Anthropic 纠正了政策，决定重新订阅。另一个人选择不用 Claude，照样能做研究。两个人都有得选，这就是我们想要的未来。**

**Anthropic，别把人类的好奇心当成对人类的威胁。**

Freedom to Research 以独立项目的身份支持 #DeClaude。无论哪家公司制定规则，我们都用同一把尺子衡量它。

---

[发起人吴超 · 我为什么从星云发起这场行动](FOUNDER.zh-CN.md)　·　[星云官网](https://xingyun.cc/)　·　ChaoxLab 托管　·　独立倡议
