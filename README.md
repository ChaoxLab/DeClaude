# Freedom to Research

**Defend the freedom to research. Oppose restrictions that stifle competition in the name of safety.**

An independent initiative founded by [Wu Chao](FOUNDER.md) · [简体中文](README.zh-CN.md) · [Join the discussion](#make-your-voice-heard)

## #DeClaude — Our First Campaign

To Anthropic, a better AI than Claude may look like a threat.<br>**To humanity, that’s progress.**

> **Please don’t dress up a <ins>competitive threat</ins> to one company as a <ins>safety risk</ins> to all of humanity.**

On December 21, 2026, Anthropic [released Opus 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6). The [pretraining restrictions it announced three days earlier](https://www.anthropic.com/news/expanding-safeguards-ai-research) are now in effect.

Anthropic can use its internal models to develop the next Claude. You pay for Opus 5.6 and ask it to help improve an optimizer so you can train a small model on one GPU. If that trips the pretraining safeguard in the Claude app, **[Opus 5.5 takes over](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=14)**.

Opus 5.6 can switch you back even further. A request that triggers the biology safeguard goes straight to **[Opus 5](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=13)**. One that triggers the cybersecurity safeguard goes straight to **[Opus 4.8](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=12)**.

The PBC in Anthropic’s name stands for Public Benefit Corporation. Its stated purpose includes [the long-term benefit of humanity](https://www.anthropic.com/company).

**Anthropic, when you say you want to protect humanity, does that include protecting our freedom to surpass you?**

## Four things we oppose

The first three concern model capabilities and research access. The fourth comes from existing contracts. **[Object to just one? Comment here ↓](#make-your-voice-heard)**

**① A blanket rule.** Opus 5.6 blocks LLM pretraining research on [data, tokenizers, architectures, optimizers and scaling](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6#llm-pretraining-research) by default, <ins>even for small models</ins>. Claude apps show a notice and automatically switch to Opus 5.5. [API developers can opt into fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/fallback-models).

**② An information gap.** Sonnet 5.6 lacks this pretraining filter. But Anthropic says [it changed how it trained both 5.6 models](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6#llm-pretraining-research) to limit gains over Opus 5.5 in pretraining research, AI architecture and kernel development. You can miss out on an expected improvement without seeing a single refusal. How much of that difference can you see before paying for a year?

**③ A double standard?** Anthropic says [its internal research models are exempt from both measures](https://www.anthropic.com/news/expanding-safeguards-ai-research) because it can secure discoveries, test them and halt a project. **On Friday you work at Anthropic. On Monday you’re back at your university. Same project, same safeguards. Which risk went up when you handed in your badge?**

**④ Barriers to competition.** The [Consumer Terms, section 3](https://www.anthropic.com/legal/consumer-terms) and [Commercial Terms, D.4](https://www.anthropic.com/legal/commercial-terms) restrict use of the services to develop competing products. A student publishes open research today and builds a company around it tomorrow. At what point must she put down the tool she’s been paying for?

[Check the scope, internal safeguards and contractual exceptions →](GUIDE.md#four-objections-and-their-sources)

## Who pays the price today?

**People who rely on a single subscription for research can least afford to switch tools.** A big company can buy a second service. A school on a tight budget has to find the money for a whole class somewhere. You may never train a model yourself and still be the student who loses a lab session.

Anthropic estimates this safeguard affects [fewer than 0.1% of sessions](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6#llm-pretraining-research). That figure covers Claude and Claude Code sessions in testing. **Of the people doing pretraining research, how many can finish their work with the model they chose?** We want Anthropic to publish that number.

[On release day, @ivanainai questioned](https://x.com/ivanainai/status/2135157017677299883) why the model sometimes imposes rules the user never asked for. Anthropic describes a troubling detail on [page 102 of its system card](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=102). **Opus 5.6 sometimes narrows or declines safe work without telling the user.** [How does this differ from a model switch?](GUIDE.md#what-a-switch-notice-can-tell-you)

<details>
<summary>Explore twelve possible effects on teaching, research, open projects and startups</summary>

These scenarios are projections from the announcement and terms. Our project hasn’t tested these scenarios on Opus 5.6.

### Learning and teaching

- **Self-taught developers and career changers.** You understand the textbook explanation of tokenization. Now you want to design a better tokenizer for your language. That step takes you into a named research category. Without a supervisor, who checks your first experiment?
- **Undergraduates and graduate students.** Your thesis compares two small architectures. You have a week of compute left. Rechecking code after switching assistants could cost you a control experiment and narrow the question your thesis can answer.
- **Teachers, teaching assistants and course designers.** A Stanford CS336 syllabus allowed conceptual questions but prohibited AI-written solutions. If even a permitted question triggers fallback, TAs may need to repeat the exercise to understand why students saw different answers from their teacher.
- **Schools and public labs on tight budgets.** A class shares one tool. If a key experiment needs a second service, can the department cover everyone? Some students may pay out of pocket. Others may have to skip the experiment.

### Doing research and checking other people’s claims

- **University researchers and data curators.** You’re testing whether removing duplicates from pretraining data really reduces costs. If you have to recheck the filtering code, your reserved compute slot may expire first.
- **Peer reviewers and independent safety evaluators.** Reading a chart is one task. Changing the mix of pretraining data and repeating the experiment is another. If you can’t finish the second, your report has to say, “We could not independently verify this finding.”
- **Language communities and nonprofit teams.** You’ve recruited volunteers and collected local language samples. If changing tools delays a tokenizer project, schools and small businesses keep paying the old rate for every document.
- **Open model maintainers and hardware engineers.** You’re improving an optimizer so training fits on a consumer GPU. If that release slips, people who already own a GPU keep renting hardware or sitting out.

### Shipping products and making payroll

- **Independent developers and contractors.** A fixed-price client will pay for two runs. If you have to change tools and redo an estimate while researching how to train on less data, the extra hours come out of your pay.
- **Model startups.** An investor wants a prototype. First you need to know when turning an open experiment into a product might trigger the competition clause. A big company’s lawyers can check while its engineers build. At a two-person company, the person reading the contract may also be the one writing the code.
- **Distributed training and shared computing teams.** You can write a scheduler. Making the most of the computing power volunteers can share for just one night may require a different optimizer. If the experiment slips a month, will the computing power available tonight still be there?
- **Developer tool builders and procurement leads.** You promised customers a particular model. After a block, you can interrupt the job or disclose a switch, retest the results and reconcile charges. Your customer calls you. Your name is on the contract.

</details>

Ordinary web development, fiction writing and general literature reviews fall outside the announced pretraining categories. [See fifteen scenarios and how to check for false positives](GUIDE.md#fifteen-work-scenarios).

## If the industry follows Anthropic’s lead

**One company’s AI can race ahead while progress in AI slows for everyone.** Anthropic is setting a dangerous precedent. It can use its latest models to build the next Claude. A university lab tackling the same problem may get switched to an older model.

### 1. AI progress slows and the gap between regions widens

**Civilization advances because every generation has the freedom to surpass those who came before.** Raising the cost of research makes it harder for poorer regions to train their own researchers. When they miss a chance to run an experiment, the world may miss a discovery.

In 2021, volunteers and collaborators pooled 91 devices. The research team added 16 cloud instances. Together they trained [a Bengali language model, sahajBERT](FOUNDER.md), in eight days. They published their methods, giving the next team working in its own language a head start.

### 2. Free competition falters and a technical lead hardens into a monopoly

**A market can give you ten companies to choose from and leave no room for an eleventh.** Competition ceases to be fair when today’s winners can dictate which tools challengers get to use. The companies best equipped to challenge Anthropic may need Claude the least. A small team building its first prototype may depend on a single subscription.

Suppose a better optimizer cuts the number of GPUs needed for training from 100 to 50. A big company can run two experiments at once. A team with 50 GPUs can finally run its first. Research on improving pretraining optimizers is on [Anthropic’s restricted list](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6#llm-pretraining-research).

### 3. Power over computing becomes power over research, and safety becomes dogma

**Whoever controls the computing power can set the terms of research.** Once universities and businesses depend on the same research tool, its owner can rewrite other people’s syllabuses, budgets and research agendas with a single policy change.

Anthropic cites safety to justify restrictions on external research while exempting its own internal models from those limits. If outside teams can also keep findings confidential, test them and halt projects, can they get the same access?

**When a company’s judgment about safety is beyond question, safety becomes an article of faith. Using control over computing power to impose that faith on everyone is the logic of totalitarianism.**

**Anthropic, when you get it wrong, who can overturn your decision?**

### 4. One company’s restrictions become a generation’s self-censorship

If one provider restricts research, you can switch. If the others follow suit, **researchers who once chose tools to fit their questions may have to choose questions their tools will allow.**

In Orwell’s *1984*, Newspeak limits thought by cutting words from the language. Imagine a teacher worried that students will hit a block halfway through a project. She cuts half a sentence from the assignment.

> Find the flaws in this model<del> and build a better one</del>.

Next year, a teaching assistant reuses the assignment. A few years later, those students become teachers.

**The class records zero refusals. Nobody asks the question anymore.**

[Read “Editing yourself before you ask” with sources for Liu Shengyu, Cheema and Sacks →](library/lines.md)

## Who is speaking out?

### What researchers and company leaders are questioning

**[Yann LeCun](https://officechai.com/ai/declaude-anthropic/)** wrote “Time to declaude”. Hugging Face co-founder **[Clément Delangue](https://x.com/ClementDelangue/status/2134178008927748568)** challenged the safety argument itself. Does putting extraordinary capabilities in fewer hands actually make the world safer?

Epic Games founder **[Tim Sweeney](https://x.com/TimSweeneyEpic/status/2134425356446601227)** framed the question in his industry. Would developers accept a rule barring them from using Unreal Engine to build products that compete with Epic?

Researcher **[Nathan Lambert](https://www.interconnects.ai/p/anthropics-guardrails-against-open)** wrote to Anthropic questioning whether one lab can solve safety alone. As restrictions on independent research grow, who will find the dangers the lab’s own researchers miss?

**[David Sacks](https://x.com/DavidSacks/status/2134348402674766170)** challenged the way competition is framed. If competition itself counts as a safety problem, couldn’t any move to weaken competition qualify as a safety measure?

### What paying customers say they did

“I canceled my Claude Max subscription and will be canceling it for my company too.” [@BitcoinMaxed](https://x.com/BitcoinMaxed/status/2134438105490784378)

“Canceled all my group's Claude subscriptions.” [@XiongChenyan](https://x.com/XiongChenyan/status/2134148604495647143)

“I just spent the last 6 hours moving my skills to use Astra and other models.” [@2023Why](https://x.com/2023Why/status/2134501943737528476)

These are self-reports. The first author canceled a personal plan and intended to cancel a company plan. We haven’t verified bills or hours.

<details>
<summary>Three more perspectives and the debate across 1,000 posts</summary>

- [@daidailoh](https://x.com/daidailoh/status/2134388199824802143) trains models from scratch for clients and studies how to pretrain with less data.
- [@thami_tsa](https://x.com/thami_tsa/status/2134229036888944857) tried a Zulu word for thanks. Qwen3-8B split it into five tokens. What if the next step is designing a tokenizer for a tiny Zulu model?
- [@daddaaff](https://x.com/daddaaff/status/2134406136317296986) turned the fallback offer around. If I get an older Claude, would you accept an older version of my library?

From 1,000 posts by 968 accounts, we separately selected [115 accounts raising specific objections and included contrary views](library/thousand.md#05). The sample cannot measure overall opposition or the number of people harmed.

</details>

### What people have built

- **Cancellation and migration.** [Guillaume Verdon](https://officechai.com/ai/declaude-anthropic/) used #DeClaude. [Emad Mostaque](https://officechai.com/ai/declaude-anthropic/) polled followers on cancellation plans. [Dump Claude](https://dumpclaude.com/) hosts a ledger of self-reported cancellations.
- **Licensing.** [Thomas Wolf](https://officechai.com/ai/hugging-face-co-founder-thomas-wolf-moots-open-source-license-that-excludes-anthropic-employees-after-company-says-itll-restrict-ai-training-capabilities-for-users-in-new-models/) proposed restrictions on Anthropic’s use of code. The Shop published [MIT + NO CLAUDE](https://github.com/the-shop/mitnc). An inference project and a research project have adopted it.
- **Website owners.** [@MaxForAI reported a call on V2EX](https://x.com/MaxForAI/status/2135128689524478393) for site owners to restrict Claude crawlers. If you control a site, you can [set a policy for training crawls by ClaudeBot](actions/README.md#05). [Search and user-directed visits have separate controls](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler).
- **Mutual help.** Freedom to Research proposes the **[DeClaude Challenge](actions/switch.md#declaude-challenge)**. Identify a step you can’t afford to lose. Someone who switched can share instructions. A second person tries them from scratch.

**Before Opus 5.6 launched, we read [1,000 posts on X](library/voices.md).** We found 211 objections (21.1%), 6 defenses of the restrictions (0.6%) and 3 mixed or conditional views (0.3%). Another 94 asked questions or relayed information (9.4%). For 686, the subject was unrelated or the author’s position was unclear (68.6%).

These selected posts came from 968 accounts. Some people posted more than once. **The percentages describe this collection alone. They cannot tell us how many people on X object, canceled or support this initiative.**

[Check 11 public figures’ statements, the 1,000 posts by category, original links and dissenting views →](library/voices.md)

## Take one action today

If you stopped using Claude tomorrow, which step would stop your work? Start there. The tools below are candidates. Test a public sample before deciding to switch.

1. **Paying out of pocket? Try a replacement before renewing.** Try ChatGPT or Gemini for papers, Codex or Aider for code, or Ollama with Qwen locally. If your essential task works and you decide to leave, [turn off renewal where you bought it](actions/switch.md#personal-subscriptions). Tell Anthropic, “I paid for [task]. I won’t renew because [reason]. Restore [capability] and I’ll reconsider.”
2. **Sign the purchase order? Pause new seats.** Have your supplier and an alternative run the same public task. Compare the actual model, bill, review deadline and data destination before expanding a contract.
3. **Still depend on Claude? Try the DeClaude Challenge.** Name the step where you get stuck. If you switched, share your steps, costs and what still fails. Save someone else the time it took you to figure it out. [Six tasks and a migration report you can copy](actions/switch.md#declaude-challenge)
4. **Maintain infrastructure? Give users a second option.** Try LiteLLM for a gateway or make the endpoint configurable in an SDK or plugin. Can someone without an Anthropic account run the first example in your docs? [Use the engineering checklist](actions/switch.md#make-the-project-work-without-claude)
5. **Control the next release? Consider MIT + NO CLAUDE.** [The Shop](https://github.com/the-shop/mitnc) published the text. [1CatRT](https://github.com/1CatAI/1CatRT/blob/main/ANNOUNCEMENT.md) and [Code as Pixels](https://github.com/Hongyang-Du/code_as_pixels/blob/main/LICENSE) adopted it. MITNC restricts Anthropic and other specified parties. Independent developers can still use Claude Code for their own projects. The license is source-available and falls outside the OSI open source definition. [Check rights and conditions first](actions/switch.md#choices-for-maintainers)
6. **Hit a block? Leave [a record someone can check](CONTRIBUTING.md#one-observation).** Note the date, task, model selected, model used, notice and charges. Ask support which rule applied and when you can expect a review. Keep originals private and remove sensitive details before sharing.
7. **Know a classmate or colleague? Test together.** Pick three [public questions](checks/questions.csv). Each person tries a different model. Compare all six results, including correct answers. Repeat after a policy change.
8. **Ready to speak up? Challenge one rule.** Choose from [ten questions](GUIDE.md#ten-questions) or [33 sourced topics](library/cite.md). Describe your experience, link the original and say what should change. Use the shared tag **#DeClaude**.

## Make your voice heard

**You can depend on Claude tomorrow and challenge this policy today.**

> **[Choose a position or leave a comment →](https://github.com/ChaoxLab/FreedomToResearch/discussions/1)**
>
> For ①, the pretraining restriction, use **Add a comment** to choose one option. **A** Limit by specific risk. **B** Keep the current rule. **C** Undecided.
>
> You can also write “I oppose ② and ③” or “I oppose all four.” Add one change you want. Your account and comment are public. Comments do not count as signatures.

### Write a post or a reply

Drafts for X and other platforms. Make the words your own.

**Post**

```text
Anthropic can compete for first place.
Humanity has no duty to keep it there.
Same researcher, same project, same safeguards.
What risk went up when the badge came off?
Publish the criteria. Let others apply.


Freedom to Research · #DeClaude
https://github.com/ChaoxLab/FreedomToResearch
```

**Reply**

```text
If you stopped using Claude tomorrow,
which part of your work would stop?
Already switched? Can you share
the steps that worked for you?

Freedom to Research · #DeClaude
https://github.com/ChaoxLab/FreedomToResearch
```

## What counts as a win?

Access to the most capable AI for research should depend on the risks of the work and the safeguards in place. The same published rules should apply to everyone, regardless of who they are, where they work or whether they might one day compete with an AI company.

Our first win will be a change in Anthropic’s rules that lets researchers use their chosen model for a legitimate task it previously blocked, with others able to verify the change under the same conditions.

**We’ll have truly won when anyone has the chance to use the best AI of today to build even better AI tomorrow.**

**Opus 5.6 is live. We want three answers from Anthropic.** A student asks [a permitted question in class](coalition/classroom.md). A reviewer [checks a published paper](checks/01-figure-5.md). An independent developer improves a tokenizer for a small model. Which steps trigger a switch? Who can review a mistake? How long will an answer take?

### Show us the evidence, Anthropic

Anthropic warns that an algorithm discovered in a small experiment can spread quickly. It [delayed a major pretraining run by at least six weeks](https://www.anthropic.com/dec-2026-aird-risk-update#page=20) while continuing smaller research projects. We take that risk seriously. Count the costs of the restrictions too.

1. **Safety gains.** For the same task, what additional harm does a blanket block prevent compared with supervised access?
2. **Collateral costs.** How much legitimate work can users finish with an older model? How much extra time and money does everyone else spend?
3. **Equal conditions.** Can outside teams that can secure, test and halt a project apply for the same capabilities? Who can overturn a mistaken refusal?

**If the people who slow down are the ones who just got a chance to enter the field, how will you show the world is safer?**

[Check the risk report, internal safeguards and how other providers draw the line](GUIDE.md#safety-and-competition)

### Put the commitments into the product

Once the rules are public, people outside the company must be able to test them. We ask Anthropic to lead on four commitments.

- **Draw the line at specific risks.** Withdraw the blanket rule across model sizes. Explain which activities are blocked and why. Demonstrate a working path for teaching, independent checks of published work and low-risk experiments.
- **Give buyers an informed choice.** Disclose capability differences by release before purchase. Show the actual model and charges after fallback. Give individuals access to review, reasons, deadlines and remedies for billing errors.
- **Let outside teams challenge you.** Publish access criteria for comparable safeguards. Narrow the competition clauses. Give examples of how independent research, open releases and commercial development are treated.
- **Let outsiders test the safety case.** Give independent evaluators the evidence to measure dangerous work stopped, legitimate research lost and what fallback restores. Let them publish disagreements. Set a date to revisit the rules.

[Read the pre-launch letter to Anthropic and its five demands](letters/01-anthropic.md) · The letter is unsent. Signing has not opened.

**If Anthropic changes the rule and you choose to subscribe again, we welcome that. If someone else can do the same research without Claude, we welcome that too. We want both of you to have a choice.**

**Anthropic, don’t treat human curiosity as a threat to humanity.**

Freedom to Research supports #DeClaude independently. We hold every provider to the same standard.

---

[Why Wu Chao started this campaign while building XINGYUN](FOUNDER.md) · [XINGYUN website](https://xingyun.cc/) · Hosted by ChaoxLab · Independent initiative
