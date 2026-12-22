# How endorsements count · 联署如何计数

[Letter / 公开信](../letters/01-anthropic.md) · [Coalition / 联盟](README.md) · [Form / 表单](../coalition/endorse.yml)

**FTR-01-v3 · Not open / 尚未开放。** No signatures have been collected. The examples below are synthetic. 尚未征集联署。以下仅为演示。

## Choosing what to support · 选择支持范围

After launch, file a **new issue for each change**. Choose personal or organizational capacity separately. Enter `FTR-01-v3`. For withdrawals, cite a previously approved ADD or FULL issue for that account or organization, such as `#123`. Changes apply to the current selection. Editing or closing an issue does not request a change.

开放后每次变更都另发一帖，个人与机构分别提交。版本填 `FTR-01-v3`。撤回请引用本账号或本机构此前已核实的 ADD 或 FULL 帖号，如 `#123`。撤回作用于该主体当前的支持范围。编辑、关帖不表示撤回。

| Request / 操作 | Tick A–E / 勾选诉求 | Effect / 结果 |
| --- | --- | --- |
| ADD | One or more / 至少一项 | Add only those demands. Checking all five does not imply FULL. 增加所选项，五项全选也不自动背书全文。 |
| FULL | None / 留空 | Endorse the entire text and all five demands. 赞成全文并支持五项。 |
| REMOVE | One or more / 至少一项 | Remove those demands and cancel FULL. 撤回所选项并取消全文背书，其余诉求保留。 |
| UNFULL | None / 留空 | End only the whole-letter endorsement. Existing demands stay. 仅取消全文背书，已支持的诉求保留。 |
| CLEAR | None / 留空 | Remove all support for this version. 撤回本版的全部支持。 |

**Example · 示例**　FULL → REMOVE B → ADD B leaves support for A–E without a whole-letter endorsement. To endorse the text again, choose FULL explicitly. 全文联署后撤回 B，再增签 B，结果是支持五项诉求。要恢复全文背书须再次选择 FULL。

**Reporting · 公布口径**　Show unique personal GitHub accounts and verified organizations in separate rows. Each row reports any active support, FULL, and A–E. These columns overlap. A FULL supporter appears once in each column. Multiple accounts may belong to one person. No headcount can be inferred. A new letter version requires fresh consent.

个人 GitHub 账号和已核验机构分行。每行列出支持任一项的主体数、全文联署数和 A–E 各项支持数。同一主体每栏最多计一次。全文联署计入每项，各栏不能相加。一个人可能有多个账号或代表机构，不能据此推算人数。新版须重新征得同意。

## Offline review · 离线复核

Use [the Python 3 script](../tools/endorsements.py) from the repository root. It uses the standard library, makes no network requests and never publishes. Keep both input files private, outside Git. Do not paste credentials or authorization documents into an issue. Only the selected public handle or authorized organization name and scope belong on an active list. Remove withdrawn entries promptly. Original public issues may remain visible.

从仓库根目录运行，工具只用 Python 3 标准库，不联网、不发布。两份输入都保存在仓库外的受限目录。请勿公开凭据、联系方式或授权文件。现行名单仅显示同意公开的账号或获授权机构名称及支持范围。核实撤回后及时更新，历史公开帖可能保留。

1. **Snapshot / 准备输入**　Use one UTF-8 JSON array of endorsement issues from a single repository. Include all pages and closed issues. Preserve the reviewed snapshot of each request. Exclude transfers and pull requests. Use GitHub REST fields `number` (positive repository issue number), `user.id` (positive numeric author ID), `user.type` (`User`) and `body` (raw Markdown with the seven form headings in order). Keep any `pull_request` marker if present so the tool can exclude it. 核查仓库、分页、截止时间和已关闭的帖子，保留每次申请经核对的原始快照。只使用同一仓库内原生联署帖，按帖号升序处理。核实账号以 GitHub 元数据为准，正文自称无效。
2. **Prepare / 导入**　Run the first command below. Every valid request starts as `pending`. Each malformed request gets an `excluded` reason. Inspect the original, including edit history and checkbox consent. Request clarification in a fresh issue if necessary. 首条命令只生成待核清单。逐帖复核原文、编辑历史、本人意愿、版本和勾选项。缺漏或歧义先排除，核清后再处理。用新文件名，勿覆盖已有复核记录。
3. **Review / 人工确认**　In a private copy of that output, edit only `review` and `org_id`. For a confirmed personal request set `review` to `verified` and leave `org_id` null. For **every** organizational request, including withdrawals, independently verify that an official public source authorizes this representative, version, operation and scope. Assign the same stable identifier across representatives and name changes, such as `org-1`. Set `review` to `authorized`. Otherwise retain `pending` or mark `rejected`. 个人核实后填 `verified`，机构每次都要查官方公开依据，核实代表权限与本次操作后填 `authorized`，并填统一机构编号 `org-正整数`，不加前导零。机构改名或更换代表沿用原编号。机构名、网址和自称本身都不足为据。复核文件由受信任的复核者保管，工具无法代查授权或发现遗漏的帖子。
4. **Recount / 重算**　Run the second command with the complete snapshot and reviewed file. Match reviewed fields and body digest before applying any approval. Count earlier verified requests before later ones regardless of file order. Repeating an active selection leaves its count unchanged. The withdrawal reference must match an earlier approved signature for the same subject. 原文或复核字段变化须重审。重复增签不重复计数。仅接受指向同一主体此前有效联署帖的撤回。跨版本、未确认、冒名撤回和格式冲突均不生效。重复帖号、缺失已复核的原帖或损坏的 JSON 会中止重算。请核查快照完整性，禁止直接把不完整结果用于更新名单。

```sh
python3 tools/endorsements.py prepare /path/to/issues.json > /path/to/pending.json
# Review a private copy saved as reviewed.json / 在私有副本 reviewed.json 中复核
python3 tools/endorsements.py count /path/to/issues.json /path/to/reviewed.json
python3 -B -m unittest discover -s tests -v
```

`accounts` and `organizations` each have `any`, `FULL` and A–E. `accepted_requests` includes repeated changes and withdrawals. `excluded_requests` groups skipped requests by reason. The draft always reports `status=not_open` and `mode=review_only`, even with synthetic totals. If a previously approved issue changes or becomes unreadable, recount stops. Reconcile against the approved snapshot before reporting, especially for withdrawals. Verify a real rendered form in the destination repository before opening.

`any` 表示本行去重后的有效主体。受理及排除请求数只用于核对帖子处理情况，不能当作人数。本稿始终显示 `status=not_open` 与 `mode=review_only`，模拟数不改变开放状态。已核实帖子发生变动或损坏时，重算会停止。请对照已核实的快照处理，防止撤回失效。正式开放前须在目标仓库核对实际渲染与导出格式，再单独更新开放状态。

## Implementation choices · 采用依据

- **Adopt**　[GitHub form schema](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-githubs-form-schema) supports a single operation, independent checkboxes and an explicit consent box. Required fields are enforced for public repositories only. Repeat validation offline. 根据 [Issues REST 格式](https://docs.github.com/en/rest/issues/issues#list-repository-issues)读取 Markdown，个人采用[稳定数字 ID](https://docs.github.com/en/rest/users/users#get-a-user-using-their-id)，用户名变化不另计。
- **Study**　[GitHub’s issue parser](https://github.com/github/issue-parser) ([MIT](https://github.com/github/issue-parser/blob/main/LICENSE)) converts form responses to JSON. Its JavaScript dependency and generic conversion do not handle authorization or partial withdrawals. 当前仅一种表单，暂不引入 npm 依赖。若表单增多或 Markdown 渲染变化，复查上游版本、维护和依赖风险后可替换导入部分。
- **Build**　Use [Python JSON](https://docs.python.org/3/library/json.html) and a strict reader for this template’s one-line labels. The reader rejects unexpected formats. Keep selection rules and human decisions separate from the import step. [Synthetic tests](../tests/test_endorsements.py) cover consent, identity, edits, withdrawals and 10,000 requests. 仅实现本表单的导入、人工复核结果比对及分项重算。模板变化后先用合成记录和实际预览核对，再接受新格式。
