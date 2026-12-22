# Why I started Freedom to Research

[Home](README.md) · [简体中文](FOUNDER.zh-CN.md)

My name is Wu Chao. I’m building a project called [XINGYUN](https://xingyun.cc/).

When I first used Claude, I worried that a handful of companies might one day control all the large language models.

I wondered if we could build an Airbnb for computing power, where people anywhere in the world could share the capacity sitting idle on their machines. Could we pool that computing power and **train a large language model that we, as ordinary people, would own together?**

That was the original idea behind XINGYUN. I saw sharing computing power as a first step toward letting all of us build, own and govern the infrastructure behind AI.

Over time, I began to imagine more.

I’d like everyone to have an AI companion that stays with them for years. I want to connect people around the world with one another and with the knowledge, computing power and other resources they need. I’d like people and their AI agents to be able to work together across organizations, build on what they learn and pass it on. As AI grows more powerful, I want it to become a resource that belongs to all of us.

Helping people and organizations do more and bringing resources together are ways to get there. **My larger goal is to help human civilization move forward.**

That’s my vision for XINGYUN. I’m still figuring out how to turn it into a product.

As it happens, my work on XINGYUN already depends a great deal on friends in Romania, the United States, the Netherlands and Japan.

We met online as complete strangers. Some let me tap into their computers’ processing power remotely. Others have helped me just as generously in other ways.

There’s something wonderful about that.

**Here I am, trying to figure out how XINGYUN could help strangers around the world build something together. And a group of people who started out as strangers are already helping me build XINGYUN.**

How much more could we do together if it were easier to work this way?

That’s one reason I care so much about the freedom to research. People who share their computing power should also have the chance to figure out how best to use it. They might come up with a better way than the big companies have.

Take distributed training, one of the things I want to explore with XINGYUN.

**A company can buy a million GPUs to train its own AI. Could a million people with one GPU each train a model of their own, together?**

Imagine a student who won’t be using his computer tonight. He’s happy to share its computing power overnight, but he needs to take it to class at eight tomorrow morning. Can one night help when a training run takes days?

In [a 2021 experiment](https://proceedings.neurips.cc/paper_files/paper/2021/file/41a60377ba920919939d83326ebee5a1-Paper.pdf#page=9), 30 Bengali-speaking volunteers and 10 other collaborators contributed time on 91 devices to train a language model for Bengali. The research team added 16 cloud instances with one T4 GPU each.

The model took eight days to converge. How much time did each volunteer device contribute? The median was about a day and a half of GPU time.

The participants even voted on what to call the model. They chose [sahajBERT](https://proceedings.neurips.cc/paper_files/paper/2021/file/41a60377ba920919939d83326ebee5a1-Paper.pdf#page=10).

Some people could leave their computers running for eight days and nights and still be unable to help. Their GPUs don’t have enough memory.

I wanted to ask Claude to help us figure out whether we could improve the optimizer used in pretraining so those people could join in with the computers they already own.

There’s reason to hope. In a small-batch experiment, the [GaLore team](https://arxiv.org/pdf/2403.03507#page=8) brought the GPU memory needed to pretrain a seven-billion-parameter model down to about 22 GB. That fits on a single 24 GB RTX 4090.

For a lab with a roomful of GPUs, that can mean savings. For someone with one card, it can mean trying the experiment at home for the first time.

Then I read [Anthropic’s announcement](https://www.anthropic.com/news/expanding-safeguards-ai-research). **Optimizers for language model pretraining were on the list of restrictions, even for very small models.**

In the Claude app, I can pay for access and select Opus 5.6. If my request triggers that pretraining safeguard, [Opus 5.5 takes over](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6#llm-pretraining-research).

Honestly, I can just about live with going from 5.6 to 5.5.

But when I’ve worked on biology questions, I’ve had Claude switch me all the way back to **Opus 5.0** many times. I really feel that difference.

Why do I pay for the most capable AI I can get? Older models often do just fine on everyday questions.

I need all the help I can get with the problems I’ve turned over and over in my head and still can’t solve.

**Yet just when I need that model most, I can’t use it.**

Back to pretraining. The [internal research models Anthropic uses to develop the next Claude are exempt from this restriction](https://www.anthropic.com/news/expanding-safeguards-ai-research).

I understand that a method that lowers training costs could also help someone build a dangerous model. Anthropic says it can keep its discoveries secure, test the models it builds with them and slow down if necessary.

I take those risks seriously, and I’m ready to discuss what safeguards we need. I have one question for Anthropic.

**If an outside lab can put the same safeguards in place, how can it get access to the same research capabilities?**

One of the things that excites me most about AI is the prospect of an ordinary person doing something that used to take a large company or institution.

Surely that includes building better AI.

That’s why I started Freedom to Research and why I oppose Anthropic’s restriction on pretraining research.

I keep thinking about that student with an eight o’clock class.

**I hope he gets the chance to contribute a night’s worth of computing power and an idea none of us thought of.**

Maybe one day he’ll have a better idea than XINGYUN.

**Then it’ll be my turn to give him some computing power.**

Wu Chao · Founder of XINGYUN and Freedom to Research

---

*Two independent teams conducted the Bengali language model and GPU memory experiments. The account of model switches during biology research comes from my own experience. What I call 5.0 is the model Anthropic calls Opus 5 in its [biology safeguards](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6#biology). We have no recorded test showing that the new rules have blocked work on XINGYUN.*
