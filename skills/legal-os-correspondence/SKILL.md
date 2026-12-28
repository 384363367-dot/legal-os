---
name: legal-os-correspondence
description: Source-locked Chinese formal-correspondence workflow for lawyer letters, payment or performance notices, reply letters, and situation statements. Use when drafting, reviewing, or quality-checking a formal external letter, demand, default notice, government/court explanation, or internal-to-external correspondence package that may affect payment, liability, rights, deadlines, litigation position, or company communications.
---

# Legal OS Correspondence

Route formal correspondence through a source-locked workflow. Keep the public Skill generic; keep case facts, private evidence, internal strategy, and sending records in the private matter workspace.

For external wording, apply the public [external-expression boundary](../legal-os-unified-intake/references/external-expression-boundary.md) by receiving audience. It limits unnecessary counterparty disclosure while preserving truthful and mandatory procedural content; it does not compress internal or client analysis.

For a new or materially changed letter that asserts, varies, preserves or waives material rights, apply the two-stage analysis, dialogue confirmation and drafting sequence in [litigation R2](../legal-os-litigation/references/pleading-drafting-rules.md). This cross-workflow reference does not make ordinary informational or business correspondence use that sequence.

## Office source policy

For a standard legal DOCX, apply [the shared Office source policy](../legal-os-unified-intake/references/office-source-policy.md) before loading any helper. Use its default light source check; preview only when the user asks or a specific visual issue needs confirmation. An explicit instruction not to preview remains a hard stop.

## Workflow

1. **Identify purpose and audience** — determine the sender, recipient, role, procedural or commercial context, purpose, desired response, deadline, delivery method, and whether the text is internal or external.
2. **Collect source material** — read the relevant contract, notices, correspondence, delivery/payment/acceptance records, evidence register, litigation analysis, and current legal research. Do not infer missing facts.
3. **Build the fact and deadline ledger** — record each material fact, amount, date, obligation, breach/status, deadline, calculation basis, and source location. Distinguish confirmed, user-stated, document-stated, inferred, and unresolved items.
4. **Choose the document type and template** — for a letter covered by R2, do this at Stage 2 after the strategy choice; otherwise follow the existing direct workflow. Identify lawyer letter, payment/performance notice, reply letter, or situation statement. Use `legal-os-template-runtime` to resolve and hash-check one approved template. Stop formal file generation with `TEMPLATE_REQUIRED` rather than inventing a layout; continue useful source analysis.
5. **Draft the external text** — for a letter covered by R2, draft after confirmation; otherwise follow the existing direct workflow. Preserve the fixed visual shell, but expand the body to match the actual chronology, breach, demand and any verified consequence or remedy necessary for the confirmed objective. Include a dispute route, cost item, preservation measure or rights reservation only when required by law/contract/procedure, actually relevant, or supported by the current objective. Do not volunteer an unraised defence, legal roadmap, evidence reserve or fallback; do not turn possible or discretionary consequences into certain threats. For the four generic standard correspondence templates, use format A by default: A4 portrait, margins top/bottom/right 2.5 cm and left 2.8 cm; title 方正小标宋简体 22 pt with fixed 30 pt line spacing; narrative body 仿宋_GB2312 16 pt with fixed 28 pt line spacing and a two-character first-line indent; a stand-alone 此致 line takes the two-character first-line indent and the following 敬礼！ line is unindented. Preserve the existing heading hierarchy, fixed letterhead, footer and right-aligned sender/date signature block. The four generic standard correspondence templates omit the opening metadata table. Follow a user-specified or receiving institution format when one applies.
6. **Run the quality gate** — verify facts, evidence, current law when cited, recipient and service information, deadline computation, attachments, expression boundaries, template fidelity, formatting, and authorization states.
7. **Release by authorization** — label draft, internal review, or external clean version. Drafting does not authorize sending, service, filing, signing, or contacting a counterparty.

## Stop conditions

Hold the affected assertion or formal letter when sender, recipient, contract/project, amount, date, obligation, deadline, delivery method, legal relationship or core evidence is missing or contradictory; continue independent source-grounded analysis and identify the gap's effect. Keep any proposition without current verified legal support pending rather than stating it as settled. If the proposed text may admit liability, waive a right or create a settlement/termination effect, resolve that rights position through R2 before formal drafting. Missing external-action authorization blocks sending, service, filing or signing; it does not by itself block analysis or preparation of the draft within the user's requested scope.

## Document controls

- Keep internal analysis, negotiation posture, escalation options, and risk ratings out of the external version.
- Apply the public external-expression boundary by audience; counterparties receive the necessary issue and response, while internal/client analysis remains complete.
- Map each material assertion and demand to supplied material; legal propositions must cite current verified authority when used.
- Treat deadline, delivery, attachment, and recipient details as substantive controls, not formatting details.
- Do not use a template or old memory to fill a factual or legal gap.
- Treat template wording as a minimum functional example, not a content ceiling. Add numbered subparts, risk warnings, calculations and attachments when the matter requires them.
- Check a routine DOCX under the shared Office source policy. Perform detailed structure checks only when requested or when a specific issue is found; retain the approved-template, content, rights, and authorization checks required by this workflow.
- For payment or collection letters, verify the necessary fact chain `legal relationship → our performance → payment obligation formed → due → unpaid`; activate special legal modules only when the actual issue requires them.

## References

- Read `references/workspace-contract.md` for inputs, outputs, and boundary states.
- Read `references/correspondence-quality-gate.md` for the mandatory release checks.
