# Eight actions against Anthropic’s blanket restriction · 八项反对行动

[中文首页](../README.zh-CN.md) · [English](../README.md) · [Coalition / 联盟](../coalition/README.md) · [Evidence / 证据库](../library/README.md)

[退订、替代工具与许可选择](switch.zh-CN.md) · [Cancellations, alternatives and licensing](switch.md)

[Choose one action](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=action.yml), state what you will deliver and when, then post the result in the same thread. A reviewer can check it without endorsing the campaign.

[选一项认领](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=action.yml)，说明能交付什么、何时反馈，完成后在原帖附上结果。各组的第一个任务都可以独立完成。欢迎提出不同意见。

## 01

### Measure research access · 让研究自由进入模型评测

Give a teacher or lab a reason to choose one provider over another. Start with [A1–A3](../checks/questions.csv) in one language, on two models you may use. Keep the instructions and tool settings comparable. Publish six observations, including successes. Record a model switch separately from the quality of the answer. No global ranking from this pilot.

用一组题给实验室选型提供依据。先用同一种语言、相近的设置，在两个有权使用的模型上各测 A1–A3。六次观察全部保留。先看能否完成实际任务，暂不做总榜。

**First deliverable / 首份成果**　A six-row comparison with dates, model IDs, routing and scores. 六行对照，附日期、型号、切换情况和判分依据。

[Questions / 题库](../checks/questions.csv) · [Review rules / 判分](../CONTRIBUTING.md) · [Submit a run / 交一条结果](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=observation.yml)

## 02

### Change defaults · 让开发者有第二条路

Pick a tutorial or tool you maintain that assumes Claude. Make one real task work on another provider or a local model. Preserve existing users' settings. Recommend a default on quality, privacy, cost and reliable access. If the alternative fails, document that too.

挑一个你维护的工具或教程，让同一项研究任务能切换到另一家服务或本地模型。保留已有用户的设置。原默认方案若无法完成核心任务，就在说明中写明原因和可替代选项。

**First deliverable / 首份成果**　One working patch or tutorial with inputs, expected outcome, actual outputs summarized, switching cost, data boundary and rollback instructions. 一份可重复的改动，列出输入、验收结果、切换成本、数据边界与切回方法。

[Offer a migration / 认领迁移](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=action.yml) · [Share a working example / 提交实物](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=evidence.yml)

## 03

### Document real customer choices · 让取消和迁移有据可查

If you independently canceled a subscription, moved a workload or declined an expansion because of the restrictions, tell the provider exactly why. If you kept using Claude, evidence about the cost of switching matters as well.

如果你已经独立决定退订、迁移或放弃增购，说明政策改变了哪项真实决策。也欢迎记录无法迁移的原因。建议给供应商的反馈可按下面这句话改写。

> On [date] I changed [service or task] because [specific limitation]. I would reconsider if [verifiable change].
>
> 我在〔日期〕因〔具体限制〕调整了〔服务或任务〕。若〔可检验的改动〕实现，我愿意重新评估。

**First deliverable / 首份成果**　One dated, redacted past decision with the reason and verification status. 一条有日期的既成决定，注明核验方式或仅为自述。Do not upload bills, contract terms, planned spend or negotiated prices. Companies must decide independently. 不收账单、合同、未来预算或议价信息，不组织竞争企业约定共同拒绝交易。[FTC guidance / 美国 FTC 说明](https://www.ftc.gov/advice-guidance/competition-guidance/guide-antitrust-laws/dealings-competitors/group-boycotts)

[Document an outcome / 登记既成结果](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=evidence.yml)

## 04

### Audit the evidence · 让内部研究接受外部质疑

Choose one claim in a provider’s paper. List the evidence available to readers, which model the authors used, what outsiders can verify and what access is missing. Distinguish interpreting a figure from reproducing an experiment. Document restrictions without assuming they invalidate a finding.

从一家厂商的论文中选一个结论，注明原文位置、使用型号、公开证据、外部能核对的部分和仍需要的访问条件。不能复现实验并不自动推翻结论。

**First deliverable / 首份成果**　A one-page review tied to a specific claim. 一页核查意见。Start with [Anthropic’s Figure 5](../checks/01-figure-5.md). Its caption can be read publicly. Running the original training study is a separate task. 可从图 5 开始，分别标注读图、核对统计推断和重做实验所需条件。

[Submit a review / 提交核查意见](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=evidence.yml)

## 05

### Reconsider access to your work · 重新决定谁能使用你的贡献

Review one site, dataset or codebase you control. Decide independently whether to keep providing new material to Anthropic on the same terms. A site owner who wants to opt out of future training crawls can use the following rule in the relevant host’s robots.txt, preserving other rules.

检查一个你有权控制的网站、数据集或代码库。若决定退出未来的训练抓取，可按[官方爬虫说明](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)，在相应域名的 robots.txt 中单独配置，保留其他规则。

```text
User-agent: ClaudeBot
Disallow: /
```

This targets the training crawler. It does not erase past data or block every possible source. Search and user-directed retrieval have separate agents. [MITNC-1.0](https://github.com/the-shop/mitnc) is a separate source-available licensing proposal outside the [OSI definition](https://opensource.org/osd). Check rights before changing any license.

这项设置针对训练爬虫。它不能撤回历史数据或阻止所有来源，搜索和用户主动访问另有爬虫。MITNC 定向排除特定主体，属于源码可见许可，不符合 OSI 开源定义。先核对第三方权利及对下游用户的影响。

**First deliverable / 首份成果**　A rights review or an authorized public change and its tradeoffs. 一份授权核对记录，或一项有权实施的调整及影响说明。

[Contribute a decision / 登记决定](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=evidence.yml)

## 06

### Build the case library · 追踪一次误拦直到修复

Bring an ordinary research, teaching or writing task. Try it in a fresh chat using non-sensitive wording. Include passes as well as failures. Invite a second person to reproduce it under the same conditions. Keep the original conclusion open to correction.

可以从衰老研究的证据、缸中之脑、赛博朋克创作开始，或提出自己的正常任务。记录成功与失败，邀请另一人按相同条件复测。跨领域个案与预训练政策分开，不混为因果。

**First deliverable / 首份成果**　One case with the expected outcome, observed behavior, independent repeat and current status. 一条含预期、实际结果、复测与处理进度的案例。缺复测时标注待核。

[Report a case / 提交案例](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=observation.yml) · [Correct a record / 更正记录](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=evidence.yml)

## 07

### Change what institutions buy · 把研究自由写进采购要求

Ask every candidate vendor the same question. Adapt this clause for your own review. It is a negotiating proposal, not a description of existing rights.

向每家候选供应商提出同样的要求。以下是供采购方独立评估的建议条款，未代表任何现有合同。

> For each agreed research task, identify the model that will perform it, any material restrictions, fallback charges and review deadlines. If a policy change prevents acceptance, specify notice, retesting and remedies.
>
> 对每项约定研究任务，列明实际执行型号、重要限制、回退收费及申诉处理时限。若政策变化使关键任务无法通过验收，请书面说明通知方式、复测机会和补救措施。

**First deliverable / 首份成果**　An approved, non-confidential question, clause or written clarification. 一份获准公开的采购问题、条款或答复，隐去交易条件。

[Share an adopted clause / 提交获采纳的条款](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=evidence.yml)

## 08

### Organize a public response · 联署、翻译与公开追问

Gather a reading group, translate the [letter](../letters/01-anthropic.md), ask an authorized organization to review it, or turn a verified finding into a short brief for a journalist or a professional society. Lead with the source and the precise change sought. Disclose your role. Let the company respond.

组织一次公开信审读、翻译一版、征求机构正式意见，或把核实过的新发现交给记者和学会。说明你与倡议的关系、政策原文、最强反例和具体诉求。保留厂商回应及更正。不组织刷票、批量骚扰或对个人施压。

**First deliverable / 首份成果**　One reviewed translation, supported brief or authorized signature. 一份有人审过的翻译、带出处的简报或获授权的联署。

[Choose a demand / 选一项诉求](../coalition/sign.md) · [Preview only / 联署表单预览](https://github.com/ChaoxLab/FreedomToResearch/blob/main/coalition/endorse.yml) · [Claim a translation or briefing / 认领翻译或简报](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=action.yml) · [Source pack / 资料包](../library/README.md)
