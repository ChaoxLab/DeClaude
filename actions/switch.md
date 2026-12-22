# How can I switch without stalling my projects?

[Back to the actions](../README.md#take-one-action-today) · [简体中文](switch.zh-CN.md)

Pick one task you have to deliver tomorrow. Finish it with a second tool today, then decide who gets the next payment. These are candidates to test. We haven’t ranked them in head-to-head trials. Check each provider’s availability, terms, costs, data handling and research restrictions.

## DeClaude Challenge

**If you stopped using Claude tomorrow, which part of your work would stop too?** Pick a single step. Define success before choosing a tool. A step you couldn’t replace is worth documenting too.

| Task and candidate | Retest |
| --- | --- |
| **Bug fix**<br>Codex or Aider | Start with the same code and failing test. Check that the fix passes the full original suite. |
| **Citations**<br>ChatGPT or Gemini | Find each passage and verify the claim, qualifications and page number. |
| **Local code**<br>Aider with Ollama and a suitable Qwen model | Try a public example offline. Inspect processes, network requests and logs. |
| **Plugins**<br>Ollama’s compatibility layer or LiteLLM | With no Anthropic key, try a plain reply, streaming and one tool call separately. |
| **Team switch**<br>Rehearse switching to an approved second backend | Disable the original service in a test environment. Check permissions, output, charges and recovery. |
| **Token count**<br>Recompute a tokenization result with Transformers | Fix the public text, tokenizer and version. Check the token sequence and count. |

**All six suggestions await testing.** The research example covers a tokenizer check only. Capabilities, licenses, availability and prices can vary. Documentation and checks follow below.

### Copy this into your notes

> Need an alternative / I switched / I can retest (pick one)<br>
> My task is [fill in]. I used Claude for [fill in]. I’m stuck at [fill in].<br>
> The public example is [fill in]. It passes if [fill in].<br>
> I tried [fill in] (tool, model, version, date). My steps were [fill in].<br>
> I got [fill in]. It took [fill in] minutes, cost [fill in] and needed these manual edits [fill in].<br>
> I still can’t [fill in]. To retest, start with [fill in].

For a request, the first three lines are enough. **Illustration only, untested.** “My plugin can chat with a local model, but tools never run. Use a test tool that returns a fixed date. It passes when the tool receives the right arguments, runs once and sends the date back to the chat.”

Label an idea **Untested**. Add repeatable steps and a successful result to mark it **Worked for me**. Use **Independently reproduced** only after someone else completes the same task from a clean setup. Keep failures, versions and differences visible. A passing example establishes only what worked under the stated conditions.

In the [public discussion](https://github.com/ChaoxLab/FreedomToResearch/discussions/1), use **Add a comment** there to share a redacted report. Omit keys, private code, customer data and full conversations.

## Personal subscriptions

- **Pro, Max or Ultra bought on the web or desktop.** Go to Settings → Billing → Cancel. Save the confirmation and end date. [Anthropic recommends](https://support.claude.com/en/articles/8325617-cancel-your-pro-max-or-ultra-subscription) cancelling at least 24 hours before the next charge. You retain access through the current period. Purchased usage credits have separate conditions.
- **Mobile purchases.** Use the original Apple or Google Play subscription channel. Requesting a refund is a separate step. [Check eligibility and instructions](https://support.claude.com/en/articles/12386328-request-a-refund-for-a-paid-claude-plan).
- **A reason you can adapt.** “I bought Claude to complete [task]. Rule [number] prevents me from doing that as planned. I’m turning off renewal. I’ll reconsider if you can demonstrate [capability].” Keep only what is true for you.

## Companies and labs

**Someone else signs the contract?** Give the budget owner a request they can use.

> Before renewal, ask the vendor to demonstrate [task] using our public sample. Get the actual model, fallback charges and deadline for reviewing mistaken blocks in writing. If the test fails, I recommend pausing new seats and pricing a second provider before we renew.

- For [Team](https://support.claude.com/en/articles/9267323-cancel-your-organization-s-team-plan-subscription), an Owner or Primary Owner uses Organization settings → Billing. Check who still needs access and records first. Cancelling limits self-service member removal.
- For [Enterprise](https://support.claude.com/en/articles/13393991-purchase-and-manage-seats-on-enterprise-plans), a self-serve annual plan can be managed by its owners in Billing. Sales-assisted customers should contact their account manager. Check notice periods and renewal dates. Review any separate API usage and other purchasing channels.
- Keep **personal cancellation, team cancellation, intent to leave and a purchase never made** separate. Only speak for your organization with authority. Each buyer makes its own decision. Keep confidential prices, agreements and customer data out of the discussion.

## Replace the task you depend on most

**Reading papers and organizing sources.** Try [ChatGPT](https://chatgpt.com/) or [Gemini](https://gemini.google.com/) on the same public paper. Ask for conclusions, page numbers and what the evidence cannot establish. Check the pages. Flag any missing qualifications.

**Writing code.** Try [Codex](https://openai.com/codex/) or [Aider](https://aider.chat/docs/llms.html) on a copy of the same known bug. Run your existing tests. Compare patches, added dependencies, manual edits and rollback. Keep private repositories away from unapproved providers.

**Keeping data on your machine.** Use [Ollama](https://github.com/ollama/ollama) to load a model that fits your hardware and licensing needs, such as a suitable [Qwen3](https://github.com/QwenLM/Qwen3) variant. Start offline with a public sample. Check where the model, plugins and logs send data before using approved material.

**Replacing a Claude API dependency.** Use [LiteLLM](https://docs.litellm.ai/docs/) to add a manual route to an approved second provider. Disconnect the primary in a test environment. Compare output format, tool calls, latency, charges and recovery. Tell users where requests will go. Never forward private inputs without approval.

**Studying the model itself.** Keep reproducible work in your own environment. Check token counts with [Transformers](https://github.com/huggingface/transformers) and assess training needs with [TorchTitan](https://github.com/pytorch/torchtitan). These tools handle experiments. You still need to assess the paper. A runnable experiment can survive a change of assistant.

**What counts as a backup?** Record model, input, result, time, cost, manual fixes and data destination on one page. Tomorrow, ask a colleague to repeat the task without the original conversation. Verify the outcome, the data rules and the switch back.

## Make the project work without Claude

These are engineering tools. Their authors are not listed as campaign supporters. Pick a real task and get it working with a public sample on a second backend. Leave private data and existing settings alone.

**SDK and plugin maintainers.** Move hard-coded endpoints and model names into configuration. Check which features you need before trying [Ollama’s Anthropic compatibility layer](https://docs.ollama.com/api/anthropic-compatibility). It implements a subset of the Messages API. Test plain responses, streaming, tool arguments and errors on the same public input. Explain unsupported features to users.

**Gateway and platform engineers.** [LiteLLM’s Messages endpoint](https://docs.litellm.ai/docs/anthropic_unified) lets applications keep the message format across providers. Offer a clearly labeled manual choice. Let administrators approve data destinations. Disable the primary in a test environment, run the task on an alternative, then switch back. Never silently reroute sensitive requests to another provider.

**Tutorial, developer environment and CI maintainers.** Start setup with a choice of backends. For example, with Aider installed, a local Ollama server running and a suitable model downloaded, follow the [Aider guide](https://aider.chat/docs/llms/ollama.html) in a test repository. Run `aider --model ollama_chat/<model>` with the name of the installed model in place of `<model>`. Ask it to add a test to a public example, inspect the diff and run the test. CI fixtures can check message formats. Record a real backend run separately before claiming compatibility.

**A proposal you can adapt for your own project**

> Add a path that works without an Anthropic account. Preserve existing user settings. A new user should be able to choose another provider or a local model and complete the same example. Record versions, actual backend, input, expected result, cost, known differences and rollback steps. Verify without an Anthropic key and check that this path makes no calls to the original provider.

A second developer should be able to start from a clean configuration and finish the task from the instructions alone. Attach their results to the proposed change. These combinations come from upstream documentation. The campaign has not run these trials.

## Choices for maintainers

To stay under an OSI open source license, keep the license and give your tutorial a working second provider. Site owners can [set a separate ClaudeBot crawling preference](README.md#05).

To restrict Anthropic’s use of new work you have authority to license, read section 2 of [MIT + NO CLAUDE](https://github.com/the-shop/mitnc/blob/main/LICENSE). Its exclusions extend to specified affiliates, representatives and systems. It limits sublicensing while allowing independent users to choose tools for their own purposes. A targeted exclusion makes this a source-available license outside [section 5 of the Open Source Definition](https://opensource.org/osd).

First [check who has authority](https://opensource.guide/legal/), earlier grants, dependency terms and downstream uses. Name the files and first version affected. Don’t claim prior permissions automatically disappear. Seek qualified advice for mixed rights. This repository has not adopted MITNC.

**Two projects in practice.** [1CatRT’s notice](https://github.com/1CatAI/1CatRT/blob/main/ANNOUNCEMENT.md) explains the exclusion and the choices independent users retain. [The Code as Pixels license](https://github.com/Hongyang-Du/code_as_pixels/blob/main/LICENSE) shows the terms in a research repository. A license governs uses of the work. It cannot technically prevent access.

**For maintainers considering MITNC.** For a new work or release you control, prepare a reviewable change using [The Shop’s adoption guide](https://github.com/the-shop/mitnc#how-to-apply-mitnc-10-to-your-repo).

1. List affected files, rights holders, third-party licenses to retain and the first affected version. Resolve permissions before changing existing terms.
2. On a branch, include the full text with the correct copyright line and retain all required notices. Avoid simply appending an exclusion to an existing MIT grant.
3. Update the README and package metadata. Where a custom SPDX identifier is appropriate, use `LicenseRef-MITNC-1.0`. Follow the package-specific examples upstream.
4. Explain who can still use the work, what changes and how to obtain earlier versions. Ask contributors and downstream users to review before deciding to release.

## Document a dispute

Keep the promise made at purchase, date, plan and version, task, actual model, notice, alternative result and charge. Retain originals privately. Ask support for restoration, review or a billing correction as appropriate. Request a written response and deadline. Refund eligibility, remedies and rights depend on the contract, purchase channel and local rules.

**A comment for the public discussion.** “I object to item [number]. I work as [role]. I used to [task]. Now [what changed]. That cost me [time or money]. By [date], please [specific change]. I’ll check by [test].” Label a concern as a concern. Redact anything sensitive.
