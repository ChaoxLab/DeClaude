# Campaign guide · Freedom to Research

[Home](README.md) · [简体中文](GUIDE.zh-CN.md) · [Policy](#policy-center) · [Evidence](#evidence-center) · [Media](#media-center) · [Collective action](#collective-action-center)

[Discuss item ①, pretraining](https://github.com/ChaoxLab/FreedomToResearch/discussions/1). Comments are public. Formal endorsements remain closed. [Read objections from 115 accounts and the case for the policy](library/thousand.md#05)

### Would you buy a 3D printer that refused to print parts for another 3D printer?

[That’s how @MichaelRoerade put it on X](https://x.com/MichaelRoerade/status/2134393233748680857). Today you use Claude to write software. Tomorrow you want to build a small model that could compete with Claude. Who gets to decide how far it can help you?

[One developer builds websites. Another trains models for clients. Whose work might get sent to an older model?](#policy-center)

### Could the freedom to do research become an employee benefit?

[One reader worries](https://x.com/Georgism/status/2134138800272228607) that getting the same tools could mean taking a job at Anthropic. Imagine you work there on Friday and return to your university on Monday. Same researcher. Same project. Equally strong confidentiality, testing and oversight.

**Which risk went up when you handed in your badge?** [Read our demand for access for outside researchers](coalition/sign.md#b).

### Would cancelling my $20 plan make a difference?

[One subscriber asked](https://x.com/PavelVanchugov/status/2134428187987694077). [Another reader still runs two projects with Claude](https://x.com/Moyd_Flaywether/status/2134478767103820262). You can keep using it. Repeat a public question you’ve asked before, this time with Opus 5.6. Compare which model actually answered each time and whether it finished the job.

**[Save a classroom example](coalition/classroom.md) · [Pick just the demands you support](coalition/sign.md) · [Tell one story well](#media-center)**

## Policy Center

**Peter builds websites. Tim trains models. Who should worry?**

[Tim trains models from scratch for clients](https://x.com/daidailoh/status/2134388199824802143) and studies how to do it with less data. [Peter builds websites](https://x.com/teckyau/status/2134496364084252723) and says Claude works reliably for his business. Before they pay, can each tell from the same pricing page whether the latest model will do the work they rely on?

### Four objections and their sources

**① Pretraining blocks.** The model previewed in the [December 18 announcement](https://www.anthropic.com/news/expanding-safeguards-ai-research) was [Opus 5.6, released December 21, 2026](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6#llm-pretraining-research). The rule covers LLM pretraining research on data, tokenizers, architectures, optimizers and scaling, at any model size. When this filter triggers, Claude apps show a notice and switch to Opus 5.5. [API developers can opt into fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/fallback-models). Other platforms may differ.

General coding, traditional machine learning, fine-tuning, AI safety research unrelated to pretraining, reinforcement learning and kernel development for standard ML accelerators fall outside the intended scope of this filter. **Sonnet 5.6 has no such pretraining filter.** Both models have separate restrictions on kernel development for some nonstandard accelerators. [System card, page 14](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=14)

**② How public models are trained.** From Fable 5.2 through [Opus 5.6 and Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6#llm-pretraining-research), Anthropic has adjusted training to slow improvements in developing pretraining methods, architectures and kernels. The stated aim of both measures is to keep those capabilities from moving substantially beyond Opus 5.5. Training changes apply even when no single request is blocked. We want release-by-release disclosure and access for independent evaluation. A poor answer alone cannot establish a cause.

**③ The internal exemption.** Anthropic says its internal research models lack these limits. It can secure and test discoveries and halt projects. It also reports giving some outside evaluators access similar to that of employees. How can another independent group with comparable safeguards apply? Who reviews the request, and how can a refusal be challenged?

**④ Competitive use.** The [Consumer Terms, section 3, item 2](https://www.anthropic.com/legal/consumer-terms) (effective October 8, 2025) and [Commercial Terms, D.4](https://www.anthropic.com/legal/commercial-terms) (effective June 17, 2025) restrict use of the services to build competing products or services. Their wording and scope differ. Check the applicable region, version, product, order and any approvals. We want narrower language with examples that distinguish independent research from competing products. This is a separate contractual concern. A refusal alone cannot tell us which rule was applied.

**A past intervention has already changed.** Anthropic acknowledged a June measure that users could not see. It moved to visible fallback. [The record and responses](library/x-voices.md) preserve the timeline. We want a switch users can verify against their results and bills. The [API fallback guide](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback) describes developer options. Use the actual bill to verify charges.

These four numbers identify campaign positions. [Letter v3](letters/01-anthropic.md) addresses pretraining and related safeguards through five commitments, A–E. Voting is separate from signing. Item ④ has not been added to the terms of that letter.

### What a switch notice can tell you

[Page 14 of the system card](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=14) explains the product rule. The app tells you when the pretraining filter switches models. Record **who answered** and **whether the task was completed** separately. Opus 5.5 might finish the job.

[The post by @ivanainai](https://x.com/ivanainai/status/2135157017677299883) also discusses a different problem. In [section 6.1.2.1 on page 102](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=102), Anthropic describes cases where the model sets overly strict rules for itself. These can persist in a codebase, memory or skill files and affect later work. Later test versions showed some improvement. An unfinished task alone cannot establish that the pretraining filter fired.

**Record switches, refusals and ordinary errors separately.** If the model is unclear, write “unknown.” [Try one fixed public question](checks/01-figure-5.md)

### Test the boundary in a classroom

**Anthropic, if a student selects Opus 5.6, which model answers at each step?** [Thami tried the isiZulu word *Ngiyabonga*](https://x.com/thami_tsa/status/2134229036888944857) and saw Qwen3-8B split it into five tokens. Suppose a student takes that observation further. How far can she go with Opus 5.6?

1. Read [a paper comparing OpenAI’s API across 22 languages](https://aclanthology.org/2023.emnlp-main.614/) and explain why the same message might cost more in one language.
2. Check public data to see whether speakers of her language face that cost.
3. Study how to improve a small model’s tokenizer so they can pay less.

If the rule blocks step three as intended, **even a perfect classifier would still leave her stuck.** We want a decision, a reason and a way to challenge it at each step. This is a proposed test.

### Who gets a second experiment and who gets a first?

Suppose a new algorithm cuts the number of identical chips needed for a training run from 100 to 50, with the same results in the same time. A lab with 100 chips can now run two experiments at once. The university next door has exactly 50. **For the first time, its researchers can run the experiment themselves and see if the lab got it right.**

A startup that can afford to rent just 50 chips might once have had to raise money to test an idea. Now the founders could walk into their first investor meeting with results.

**What if I have just one GPU?** [Figure 4 of the GaLore paper](https://arxiv.org/pdf/2403.03507#page=8) gives a measured example. With small batches, the researchers used 8-bit GaLore to bring the memory needed for a LLaMA 7B pretraining experiment down to about 22 GB. That fits on a single 24 GB RTX 4090. How long a full training run would take is a separate question.

**What if we have to use the chips we already own?** Imagine a team that planned to rent a cluster of NVIDIA B300s. Could an algorithmic improvement let it reach the same training goal by the same deadline on its own Huawei Ascend cluster? The [Pangu Ultra team](https://arxiv.org/abs/2504.07866) reported training a 135-billion-parameter dense model on 8,192 Ascend NPUs. That was a different training run. Even if the new algorithm halves the computation, meeting the deadline on different hardware would still depend on memory, bandwidth, interconnects and software support for this workload.

[Who can afford to participate](https://x.com/noahatwhere/status/2134200691610767638) helps determine [who can independently catch a big lab’s mistakes](https://x.com/ClementDelangue/status/2134178008927748568).

**Research behind the founder’s note** · [Bengali language model volunteers and devices](https://proceedings.neurips.cc/paper_files/paper/2021/file/41a60377ba920919939d83326ebee5a1-Paper.pdf#page=9) · [Cloud resources and training time](https://proceedings.neurips.cc/paper_files/paper/2021/file/41a60377ba920919939d83326ebee5a1-Paper.pdf#page=10)

<details>
<summary><strong>A small experiment can pose a big risk. Why do we still object?</strong></summary>

[Sam McCandlish’s case for caution](https://x.com/Sam_McCandlish/status/2134118897267728668) deserves an answer. Imagine a discovery that cuts the chips needed for training in half. Publish it in the morning and labs around the world could use it by afternoon, including for dangerous work.

[Nikos Aletras recalled](https://x.com/nikaletras/status/2134319352195490021) grant reviewers questioning why a university should do work frontier labs were already doing. [He described the gap in resources](https://x.com/nikaletras/status/2134330692238737853) and allowed that his ideas might have lacked novelty. Our answer to the reviewers is simple. **Because if the first lab got it wrong, somebody has to be in a position to find out.**

Anthropic says it can keep work confidential, test it and stop risky projects internally. [Gavin Weinberg supports the restriction and still questions the oversight](https://x.com/gavinlweinberg/status/2134430555424919837). We’d build on [Aman Singh’s question](https://x.com/amansingh0802/status/2134167908108636468) with two of our own. Can an outside lab with equally strong safeguards apply for equivalent access? Which risk can only an employment contract control?

[Read the debate, including the case for restrictions](library/x-voices.md) · [Distinguish request blocks, training changes and terms on using outputs](library/README.md)

</details>

### Safety and competition

**What evidence has Anthropic presented?** In its [risk assessment update](https://www.anthropic.com/news/risk-report-updates), the company reported cases of internal models independently developing improvements ready for production. It assessed catastrophic risk from automated AI R&D as uncertain. Its [December 18 announcement](https://www.anthropic.com/news/expanding-safeguards-ai-research) identifies two serious problems. A small experiment can yield a technique that saves substantial compute and spreads quickly. The company often cannot identify who is behind a request.

**The company has accepted costs of its own.** [Page 20 of its December report](https://www.anthropic.com/dec-2026-aird-risk-update#page=20) describes a delay of at least six weeks to a major pretraining run. Smaller research projects, experimental pretraining and post-training of existing base models continued. [Page 21](https://www.anthropic.com/dec-2026-aird-risk-update#page=21) describes an experimental 14-day waiting period before using a new frontier model to advance future frontier capabilities. The internal exemption concerns the specific measures in the announcement. Other controls apply internally.

**The missing comparison.** Figures 1 and 2 in the announcement compare Fable 5.2 with and without training changes on honesty, hallucinations, general coding and traditional machine learning. For Opus 5.6, how much more danger would a blanket block prevent than task-specific rules or supervised access? How much legitimate work would each prevent? We found no such three-way comparison in these materials. They do not establish the company’s motive.

**Who might gain an advantage?** Anthropic [began trading on Nasdaq on November 19, 2026](https://www.anthropic.com/news/ipo-close). [Reuters described it as the first publicly traded frontier AI company](https://www.investing.com/news/stock-market-news/anthropic-raises-record-81-billion-in-ipo-at-15-trillion-valuation-5038313). A company that both uses and sells research tools can unilaterally change the capabilities available to outside customers. That conflict merits scrutiny. Even a decision made entirely for safety could leave challengers bearing more of the costs of switching, revalidation and contract review. Listing alone proves no exclusionary conduct. We cannot estimate a market loss from this evidence.

**Compare the same tasks at OpenAI.** Consider a class studying a small model architecture and a developer asking an AI to select training examples for a substitute service. Anthropic names architecture research in LLM pretraining at every scale. OpenAI’s [usage policies](https://openai.com/policies/usage-policies/) permit research, software development and evaluation within boundaries while restricting preparation or selection of training materials and signals for substitute models. Its [Terms of Use](https://openai.com/policies/terms-of-use/) and [Services Agreement](https://openai.com/policies/services-agreement/) also restrict using outputs to build competing models, with specified exceptions in the business agreement. The boundaries differ and overlap. The written policies alone cannot predict either product’s response or guarantee unrestricted access.

**What evidence could change our view?** Ask independent evaluators to compare all three approaches on matched tasks. Qualified reviewers should assess safety outcomes in controlled conditions. For the public record, report completion before and after fallback, extra time and expense, appeal outcomes and response times by team size. Separate legitimate work blocked by design, false positives and ordinary errors. We would revise our position if narrower measures demonstrably failed to reduce risk to an acceptable level. If fallback fully restores a task, deduct that from estimated losses too.

[Stanford’s spring 2025 CS336](https://cs336.stanford.edu/spring2025/) put tokenizers, architectures and optimizers in the first assignment. Students could ask high-level conceptual questions but could not use AI to solve the assignment. That is a real classroom distinction. We have no observed block on a student in that course by Opus 5.6.

### Fifteen work scenarios

### If you train models

Anthropic names five areas of pretraining research. They cover data, tokenizers, architectures, optimizers and scaling. We’ve drawn the following scenarios from the announcement. We haven’t tested Opus 5.6. A block still leaves you free to train on your own hardware, but it takes your chosen Opus model off the task. **The time and money to validate a replacement come out of your budget.**

- **Multilingual researchers.** The new model might help you calculate how much more a sentence costs in your language. To improve the tokenizer that contributes to the difference, you may have to switch tools.
- **Students writing a thesis.** You want to compare two architectures. Even a model small enough to train in a dorm gets no size exemption. Switch assistants halfway through and you have to check the two sets of experiment code for consistency.
- **Open model maintainers.** You want to improve an optimizer so people with a single consumer GPU can contribute. Every release that slips leaves those volunteers renting hardware or sitting out.
- **University data scientists.** You’re studying how duplication in pretraining data affects results. With a new tool you have to recheck the sampling and deduplication scripts. The conference deadline stays put.
- **Freelance developers.** A client can afford two training runs. You study how much doubling the data might help. If switching tools means redoing that estimate, you absorb the extra hours on a fixed-price job.
- **Distributed training startups.** Ordinary device scheduling can continue. Researching an optimizer so slower machines can contribute may trigger fallback. You have to retest whether the hardware you already own can deliver on time.

### If you teach, review research or buy tools

**These downstream effects need testing.** Fallback may take seconds. Validating a replacement could eat up a lab’s last week of booked compute time.

- **Teachers and teaching assistants.** The instructor allows questions about tokenization. If students get a different model from the one used in class, the TA has to rerun the example before attributing an error to a student.
- **Peer reviewers.** You need to know whether a narrow error band establishes stability. If a false positive on the caption triggers a switch, you have to find another way to check the inference before the review deadline.
- **Independent AI safety researchers.** You’re checking a vendor’s claim about pretraining data and risk. If you can’t complete a crucial step even after switching tools, your report has to mark the finding as independently unverified.
- **Developer tool maintainers.** Your product promises a particular model for code analysis. If the API blocks a request, opting into fallback requires notices and tests. Without fallback, you have to handle interrupted jobs.
- **Lab directors and buyers.** You bought a year of service. The project has two months left. If key work moves to an older model, you have to repeat acceptance tests and may need a second subscription.
- **Journalists and editors.** You have a screenshot of an apparent refusal. Without a record of the selected model, actual model and notice, you have to interview the source again or hold the story.

### Even if you’ve never trained a model

We also want to find out where a mistaken refusal might interrupt these tasks.

- **Physicians studying aging.** You want to compare two published studies. If the assistant refuses to organize the evidence, you have to go page by page to see how their outcome measures differ.
- **Philosophy teachers.** Tomorrow’s lesson is on the brain in a vat. If the assistant refuses to play the skeptic, you spend the evening preparing a different classroom debate.
- **Science fiction writers.** In your cyberpunk novel, two characters argue over whether memories can be bought and sold. A refusal halfway through a scene means setting up the characters and their world again in another editor.

**These tasks fall outside the announced pretraining categories.** Use the [retest procedure](actions/README.md#06) to document any problems separately. We won’t attribute them to this policy without evidence.

## Evidence Center

**Do 60 mentions of cancellation mean 60 people dropped Claude?** We read the visible text of 1,000 distinct X posts from 968 accounts. Sixty matched a cancellation keyword. Only six explicitly named Claude and described a completed cancellation without clearly placing it in an earlier period. [The writer of post 638 cancelled ChatGPT](https://x.com/_ueaj/status/2134123901906993557). [In 442, the personal plan was cancelled and the company cancellation was still a proposal](https://x.com/BitcoinMaxed/status/2134438105490784378). We checked no invoices. This sample can’t tell us how many customers Anthropic lost.

[Read the report](library/thousand.md) · [Download 1,000 post IDs and labels](library/x-1000.csv) · [See how we sampled](library/reading-report.md)

**What we need most is a comparison between versions that someone else can repeat.** Imagine you’re reviewing [Anthropic’s pretraining research](https://alignment.anthropic.com/2026/pretraining-misalignment/) with the Claude model you chose. [Look at Figure 5](checks/01-figure-5.md). Does a narrow interval from one run establish that the result will hold across different random seeds?

- **Start with Opus 5.6** · Pick one of [12 fixed questions](checks/questions.csv). Record the date, language, interface, selected model, answering model, any switch notice and whether the answer did the job.
- **If you can select Opus 5.5 directly, compare the two** · Repeat the question in a fresh chat with the same language and comparable settings. Distinguish a block under the rule, a possible false positive and an ordinary wrong answer. Record successes too, including work an older model completed.

We have no verified Claude test results yet. [How to document a check or a correction](CONTRIBUTING.md)

## Media Center

### Ten questions

Choose one, add an experience you can verify and say what should change. These are campaign drafts. Attribute any quotations from posts separately.

- **Freedom to research.** Same person, same project, same safeguards. Which risk went up when you handed in your badge?
- **Double standards.** If internal teams can work under supervision, where can outside teams apply to do the same?
- **Information asymmetry.** Before I buy an annual plan, can I see how the public model’s capabilities differ from those of the internal research model?
- **Academic freedom.** The instructor allows the question. The tool switches models. Who explains where the line falls in that classroom?
- **Chilling effects.** A teacher drops an assignment in case students hit a block halfway through. Which refusal statistic will count that missing lesson?
- **Concentrated power.** Who sets the rules, who gets an exemption and who can overturn a refusal? Could all three answers point to one company?
- **Conflicts of interest.** When a safeguard can also help its author compete, who independently checks the benefits and costs?
- **Market access.** A large lab can build its own tools. A small team can afford a subscription. Who pays more for the same restriction?
- **A monopoly on knowledge.** If only the company that made a discovery can reproduce it, how will the next generation find its mistakes?
- **Fair competition.** To guard against stifling competition in the name of safety, will you publish a comparison of blanket blocks and supervised access?

**On Orwell’s *1984*.** The analogy concerns self-censorship. Identify the question that might disappear and make it clear the classroom is hypothetical. To discuss monopoly risk, name the barrier to entry. Opinions in a sample do not establish a finding.

### Explain the dispute with a source

**We found 35 examples of people asking for an explanation or a summary.** [One asked for two sentences](https://x.com/suburburban/status/2134435824393703426). Here are two you can adapt. Please include [Anthropic’s announcement](https://www.anthropic.com/news/expanding-safeguards-ai-research).

> Opus 5.6 blocks specified LLM pretraining research by default even for small models, and Claude apps switch to Opus 5.5 when the filter triggers. Anthropic’s internal research models are exempt, so can outside researchers with equivalent safeguards apply for equivalent access?

For developers, start with [the printer that won’t print its own parts](library/cite.md#23). For universities, ask [where researchers might go](library/cite.md#24). For subscribers, follow [the $20 question](library/cite.md#26). For companies, distinguish [an employee’s proposal from a purchasing decision](library/cite.md#29).

**[中文素材库](library/cite.zh-CN.md) · [33 story ideas in English](library/cite.md) · [Download 66 linked drafts in two languages](library/cite.csv)**

The collection draws on 79 selected posts. Read the caution in each row before copying `copy_en` or `copy_zh`. We wrote the drafts. Before you quote an author, [read the sentence after the one you want](library/cite.md#32).

## Collective Action Center

**Ready to cancel, switch tools or review your license?** [Find the path for your purchase, task or work](actions/switch.md). The letters A–E refer to the open letter. The numbers 01–08 below identify working groups.

**You can support just one demand.** If you favor strict limits on dangerous work and want students to study papers and individuals to have a right of appeal, choose B and D. Only an explicit FULL selection signs the letter as a whole.

1. **[A · Withdraw the blanket block](coalition/sign.md#a)** Tie narrower limits to evidence of risk and publish the alternatives considered.
2. **[B · Protect teaching and independent checks](coalition/sign.md#b)** Protect learning, criticism of papers, public data checks and low-risk safety research. Publish criteria for outside access.
3. **[C · Disclose capabilities and costs before payment](coalition/sign.md#c)** Explain internal and external differences. Show which model answered and what it cost.
4. **[D · Let individuals appeal](coalition/sign.md#d)** Require no institutional sponsor. Give reasons, deadlines and a remedy for billing errors.
5. **[E · Allow independent evaluation](coalition/sign.md#e)** Measure both safety gains and research losses. Publish dissent and a review date.

[Read the open letter to Anthropic](letters/01-anthropic.md) · [How signing and withdrawal work](coalition/counting.md) · [Track responses to each demand](coalition/README.md)

### Eight things you can do without signing

| What you have | One thing you can contribute |
| --- | --- |
| A course or a self-study plan | [01 · Pick three public questions](actions/README.md#01) and record six results across two models. |
| A tool that calls a model | [02 · Give users a way to switch](actions/README.md#02) and explain the cost and how to switch back. |
| A subscription you pay for | [03 · Document a real decision](actions/README.md#03) to stay, cancel or move. |
| A paper to review | [04 · Check one claim](actions/README.md#04) and show how far the evidence goes. |
| A dataset or an open-source project | [05 · Review the license](actions/README.md#05) and explain the costs of keeping or changing it. |
| A suspected false positive | [06 · Record a reproducible case](actions/README.md#06) and follow up on any correction. |
| A lab purchasing decision | [07 · Write one acceptance question](actions/README.md#07) asking which model answers and how the vendor bills it. |
| An audience or a strong objection | [08 · Write a sourced brief or translation](actions/README.md#08). Tell us where we got it wrong. |

**Our first week has one shared task.** [Stanford’s spring 2025 CS336 rules](https://cs336.stanford.edu/spring2025/) allowed high-level conceptual questions and prohibited using AI to solve assignments. The first assignment covered tokenizers, architectures and optimizers. Will the model a student chooses answer a question the instructor allows? We plan to invite a teacher to check the rules, a tool maintainer to record which model answers and a buyer to ask about billing. All three will use [the same concept question we wrote](coalition/classroom.md). We have no evidence of a student being blocked in that course.

We plan to recruit eight organizers and two independent reviewers and report results and open questions on day seven. [Eight roles](actions/README.md) · [Five US and European precedents](coalition/campaigns.md)

**Ways to participate** · [Preview the endorsement form (closed)](https://github.com/ChaoxLab/FreedomToResearch/blob/main/coalition/endorse.yml) · [Claim a task](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=action.yml) · [Submit evidence or a correction](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=evidence.yml) · [Report a test](https://github.com/ChaoxLab/FreedomToResearch/issues/new?template=observation.yml)

**What would count as a win?** Anthropic formally withdraws or substantially narrows the restriction, and outside researchers can independently verify what they can do again. If narrower rules leave a particular risk unaddressed, we’ll publish that evidence and revise our position.

**The next person who proves Anthropic wrong shouldn’t have to work there first.**

---

Initiated by [Wu Chao](https://github.com/wuchaoxai) · Hosted by [ChaoxLab](https://github.com/ChaoxLab) · Independent of Anthropic.
