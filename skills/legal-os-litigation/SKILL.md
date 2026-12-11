---
name: legal-os-litigation
description: Source-locked Chinese civil and criminal litigation workflow covering litigation analysis, evidence mapping, legal research, advocacy briefs, and quality-gated pleading documents. Use when reviewing a litigation matter, organizing facts and evidence, checking current legal authority, drafting a complaint/defence/arbitration or advocacy document, building an evidence catalogue, or preparing a source-traceable internal review package.
---

# Legal OS Litigation

Route a Chinese litigation matter through the private Legal OS workspaces in a fixed order. Keep the public skill generic and keep case facts, private evidence, internal strategy, and unverified legal propositions in the matter workspace only.

For external pleadings and procedural submissions, apply the public [external-expression boundary](../legal-os-unified-intake/references/external-expression-boundary.md) according to the receiving body and procedural duty. It limits unnecessary opponent disclosure but never suppresses a required procedural response or complete internal/client analysis.

## Office source policy

For pleading and evidence-catalogue DOCX artifacts, apply [the shared Office source policy](../legal-os-unified-intake/references/office-source-policy.md) before loading any document helper.

## Advocacy-document trigger

For a task that drafts, reviews or revises an advocacy artifact, first classify
the ordinary Litigation route and apply the following exact `document_variant`
after R1 identifies the procedure, represented role, stage and scope. Recognize
both named documents (代理词、庭前/庭后代理意见、补充/专项代理意见) and
artifact-function requests such as “as counsel, submit a focused opinion on the
payment amount”. A mere mention of “代理词” inside a complaint, answer,
quotation or source file does not trigger the supplement.

- `advocacy-brief` — complete advocacy submission;
- `pre-hearing-advocacy-opinion` — pre-hearing opinion;
- `post-hearing-advocacy-brief` — post-hearing brief/opinion; or
- `supplemental-advocacy-opinion` — focused supplemental/special opinion.

Load [the advocacy drafting rules](references/advocacy-drafting-rules.md) once
for the triggered artifact. `advocacy-brief` is a complete brief;
`post-hearing-advocacy-brief` is complete for its confirmed scope. When the
represented party is a defendant/respondent whose answer has already been
filed, its default post-hearing scope is a two-source supplement of that answer:
use the answer as the baseline and cover material actual oral assertions and
late-filed written opinions. An explicit whole-case request overrides that
answer-based default and remains `post-hearing-advocacy-brief`; an explicit
narrower request uses `supplemental-advocacy-opinion`. A supplement to an
already-filed answer is not focused merely because it is a supplement. In other
post-hearing situations, preserve the existing rule: use the post-hearing
variant for the complete confirmed scope and use the supplemental variant only
when the user specifically narrows the scope. The pre-hearing and supplemental
variants are likewise limited to their declared scope. Review-only work invokes
the substantive checks but does not invent prior approvals or silently start
drafting. T-02 remains the single primary pleading route; these variants do not
create a new route, Skill, template approval or quality gate. The formal file
follows the Template and format rule below. A complaint,
answer, appeal, evidence comment or hearing outline does not load the advocacy
supplement solely because it is litigation work. If a task contains separate
artifacts, classify and load rules for each artifact independently.

## Workflow

1. **Intake and role** — identify the procedural posture, party represented, requested outcome, deadlines, and the materials actually supplied. Scan actual service, deadline basis and backward work plan first under R1, including new procedural documents in an existing matter. Identify the current objective and requested relief or defence scope from current material; keep unresolved parts pending rather than completing them by inference. For new or materially changed work covered by R2, complete its analysis and obtain the user's strategy choice in normal dialogue before formal drafting, subject to R2’s explicit user-directed draft-first exception. Do not invent missing facts. For an existing matter, treat the latest verified procedural status, judgment, new evidence and opponent position as the current authority; preserve superseded statuses only as history. For a new matter, separate confirmed facts from facts still requiring verification before choosing a theory.
2. **Litigation analysis** — build the issues, claims/defences, elements, disputed facts, procedural risks, and decision points. Separate facts from hypotheses and strategy. When the advocacy trigger applies, read `references/advocacy-drafting-rules.md` once and apply its A01–A12 supplement while retaining R1–R16, the existing workspace ledgers, template controls and external-expression boundary; keep a focused supplemental opinion within its declared issue scope.
3. **Evidence mapping** — map each material fact or proposition to an evidence item, source location, authentication/availability note, and gap status. Mark contradictions and missing originals.
4. **Legal and case research** — send current-law questions to the T-05 default `cn-legal-research` adapter and case-comparison questions to `cn-case-hub` when those capabilities are needed. `cn-law-hub` is a compatibility path only. Current-law outputs must identify version, effect, article/pinpoint and temporal application. Case outputs must identify source verification, procedure chain, relevance/direction matrix and decision-fork variables. Do not use a remembered rule or remembered case as a citation.
5. **Research-to-strategy handoff** — convert verified research into an action matrix before drafting: `decision-fork variable → matter fact → supporting/adverse evidence → evidence_gap → opponent attack → evidence action → argument/procedural action`. A high-relevance adverse case (`A-`) must be distinguished or expressly carried as risk; never omit it merely because it is adverse. See `references/case-research-handoff.md`.
6. **Confirmed-section pleading assembly** — under R2, including its explicit user-directed early-drafting exception, use `legal-os-template-runtime` to resolve and hash-check the template for each requested artifact under the Template and format rule. Apply R2’s single conclusions table prerequisite, sole user-directed early-drafting exception and confirmation of the whole structure card before section drafting and separate confirmation of every section before final assembly. Apply R8 to determine requested deliverables and handle legacy paired-template metadata without automatically producing a catalogue. Preserve the fixed visual shell, but expand facts, claims/defences, legal grounds, calculations and subsections to the depth required by the matter. Maintain evidence names, numbers, page locations and proof purposes in the internal index and, when requested or procedurally required, the separate evidence catalogue. Keep the pleading free of a standalone evidence-source section. Keep internal analysis out of the external version.
7. **Quality gate** — check fact–evidence–authority–relief/defence alignment, party identity, jurisdiction, amount, dates, case number, procedural posture, numbering, A4 layout, page numbers, evidence-table headers, cross-artifact numbering and template fidelity. When the advocacy supplement is loaded, also perform A-Q1–A-Q4 and ART in the existing `references/pleading-quality-gate.md` review.
8. **Release boundary** — label outputs as draft, internal review, or final clean version. Filing, service, sending, signing, or other external action requires separate user authorization.

## Stop conditions

Hold the affected claim, defence, figure or formal assertion when a material party identity, amount, date, case number, forum, legal relationship, requested relief or core evidence is missing or contradictory. Continue independent source-grounded analysis and identify each gap's effect; never fill it with a template, old memory or inference. If an applicable legal proposition lacks a current verified source, keep that proposition pending and do not state it as verified in a formal pleading. Template holds under the Template and format rule stop the formal file, not useful Stage 1 analysis.

## Document controls

- Analyse civil first instance, appeal, retrial and enforcement, and criminal defence, complaints and victim representation using the actual role and stage under R1. The bundled catalog registers civil complaints and answers, commercial and labour/personnel arbitration applications and answers, and evidence catalogues. Verify actual approval, current path, integrity and resolution before claiming formal-file capability. See the three capability levels in `references/workspace-contract.md`.
- Classify `procedure_type`, `pleading_role`, `pleading_stage` and `document_variant` before resolving a template. Do not use the commercial-arbitration template for a labour/personnel arbitration matter.
- For a claimant's initial complaint, arbitration application, payment-order application or equivalent first request, apply the initial-claim stance gate in `references/pleading-drafting-rules.md`: establish the represented party's claim affirmatively, keep speculative opponent arguments and response strategy in the internal workspace, and admit an exception only when it is actually raised or necessary to establish the claim or required procedure.
- Treat the public external-expression boundary and R13–R16 as a disclosure-selection layer for external pleadings; do not use it to suppress adverse facts, risk or complete analysis in internal or client-facing work.
- Establish and maintain the internal ledgers in `references/workspace-contract.md` from intake. Generate user delivery files under R8, after the R2 drafting controls.
- Do not create an independent “证据和证据来源” or equivalent evidence-source chapter inside a complaint, application or answer. Court, tribunal or institution evidence requirements are satisfied through the applicable evidence catalogue and evidence materials under R8.
- Labour/personnel arbitration templates must not request arbitration costs from the opposing party. Article 53 of the PRC Labour Dispute Mediation and Arbitration Law states that labour-dispute arbitration is free of charge.
- Treat template sections as minimum functions, not a content ceiling. Never compress a complex pleading into sample placeholder prose merely to preserve the original paragraph count.
- Preserve traceability from each material statement to supplied material and, for legal propositions, to verified authority.
- Keep internal strategy and risk ratings in the internal package; remove them from any external-facing document.
- Use minimal, granular edits when editing an existing document; preserve wording unless the material is unsupported or a necessary protection is missing.
- Check the DOCX under the shared Office source policy.
- Keep related pleadings, evidence catalogues, written submissions and hearing statements substantively consistent in party identity, dates, amounts, legal relationship, performance and core facts; record the difference and legal effect when new evidence or procedure requires a change.

## Template and format rule

This is the single rule for how a litigation document gets its format. Where a template is registered, use the template; where no template is registered, use default format A. **有已登记、已批准的模板，就用模板；没有登记模板的，就用格式 A。** How the document is written and how it is structured — its issues, order and reasoning — are never supplied by a template: they are decided at the time under the substantive rules for that document type (R1–R16, the advocacy A01–A12 where triggered) and the actual matter. No other file restates this rule; they refer here.

1. **A template is registered and resolves to exactly one approved file.** Use it. Resolve and hash-check it through `legal-os-template-runtime`; pass `--with-evidence-catalog` when a separate evidence catalogue is required.
2. **No template is registered for the document type.** Run the resolver with `--allow-unregistered`; it returns `TEMPLATE_UNREGISTERED`. Do not stop: generate the file on default format A below and mark it `未登记模板`.
3. **A template is registered but cannot be resolved to exactly one approved file** (`TEMPLATE_REQUIRED`, `TEMPLATE_AMBIGUOUS`, `TEMPLATE_INTEGRITY_FAIL`). Hold the formal file. Do not substitute another document type's template and do not fall back to default format A.

Template status affects the formal file only. It never changes the substantive rules, the R2 structure and section confirmations, the A-Q/ART review or the release authorization, and a generated file is a draft until those are passed and the release is authorized.

**Default format A** governs appearance only: A4 portrait; margins top, bottom and right 2.5 cm, left 2.8 cm; document title 方正小标宋简体 22 pt with fixed 30 pt line spacing; narrative body 仿宋_GB2312 16 pt with fixed 28 pt line spacing and a two-character first-line indent; preserve the existing hierarchical headings (level-one “一、二、三” in 黑体 三号 bold); party and case-caption lines, 案由 and the signature block remain unindented, while a stand-alone 此致 line takes the two-character first-line indent and the receiving court, tribunal or institution on the next line is unindented; the signature block is right-aligned; do not embed a seal image. Follow a user-specified or receiving court/arbitral body format when one applies. The six registered generic pleading templates use the same title/body defaults and margins. Keep this rule synchronized with `assets/templates/法律文书标准格式说明.docx`.

## References

- For the module contract and artifact boundaries, read `references/workspace-contract.md`.
- For the v0.7.0 case-research-to-strategy handoff, read `references/case-research-handoff.md`.
- For the reusable R1–R16 complaint/application/answer method, including the initial-claim stance gate, read `references/pleading-drafting-rules.md`.
- For 代理词, 庭后代理意见 and focused supplemental advocacy opinions, read `references/advocacy-drafting-rules.md` after classifying the exact `document_variant` above.
- For the pleading quality gate and release labels, read `references/pleading-quality-gate.md`.
- For the verified legal basis of the labour-arbitration cost exclusion, read `references/labor-arbitration-authority.md`.

- For role-specific structure selection, consult `assets/诉讼文书结构参考.docx` as a drafting reference. Resolve the exact formal variant separately.
