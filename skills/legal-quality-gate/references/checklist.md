# Legal Quality Gate Checklist

## 1. Fact Gate

- Party names and legal identity are consistent.
- The represented or reviewing party and the counterparty are correctly identified.
- Amounts, dates, contract numbers, project names, case numbers, court/arbitration bodies, and procedural stages match current materials.
- Payment, delivery, acceptance, warranty, invoice, breach, termination, settlement, withdrawal, and enforcement facts are evidenced.
- Old memory is treated only as a clue unless current material confirms it.

## 2. Evidence Gate

- Every claim in a formal document maps to evidence or is removed.
- Evidence catalog proof items correspond to claims, defenses, or disputed issues.
- Communications, demand letters, meeting notes, and negotiation records are not overstated as proof of completion, acceptance, or debt confirmation unless they actually prove that point.
- Cost lists, quotations, payment requests, internal statistics, discussions and unilateral statements prove only what they record or assert. Confirm actual performance, acceptance or debt only when the contract, delivery, acceptance, payment, signed record, system record or another adequate evidence chain supports that further fact.
- Page numbers are left blank or marked pending if not confirmed.

## 2.1 Contract Protection and Amount Chain

- Confirm Contract Final meets the substantive risk-mapping and approved-compromise controls in the Contract Skill, with its review record bound to the final artifact.
- For R0/R1 contract light review, verify an actual source-bound redline and a human judgment of the specific change's nature, scope, legal effect and core-risk impact; protected legal domains remain on full review.
- For internal drafts, source gaps and `unable-to-verify` amount records remain warnings and the result stays `DRAFT_ONLY`; malformed records, definite arithmetic/factor errors and independent hard-gate failures remain `BLOCKED`.
- For a formal amount conclusion, confirm the Data Verification amount-chain review is present when required, matches the final artifact and has been reconciled by a human; when `--amount-review-required` is active, a missing record blocks Final. Arithmetic review does not establish legal entitlement.
- When a prior sign-off is rebound, confirm its exact old artifact/sign-off proof and independently rerun the ordinary release gates; content-change candidates and stale hashes are not releasable.

## 3. Legal Authority Gate

- Chinese legal authorities are current and effective.
- Key provisions that materially affect the conclusion are quoted or accurately summarized according to document length.
- Cases, policy guidance, local rules, public registration, enforcement information, and qualification information are verified before use.
- Third-party legal skills or old notes are not treated as sources of law.

## 4. Expression Gate

- Formal text contains no internal strategy, risk memo, backup argument, AI/process note, temporary path, OCR note, or model judgment.
- No unnecessary admission of fault, concession, waiver, settlement signal, or acceptance of changed commercial terms.
- Tone is restrained, factual, and suitable for the recipient.
- Government/court materials are not written as emotional accusations.

## 5. Format Gate

- Word/PDF/Excel/table deliverables are complete, readable, and suitable for their stated use. For legal DOCX, default to confirming that the file opens and is readable, is complete, and correctly reflects the requested edits and their direct impact; perform detailed structure checks only when requested or when a specific issue is found. For ordinary Excel, verify the editable workbook structure, content, formulas and errors as applicable. Apply the shared visual mode; preview DOCX only when requested or when a concrete visual issue needs confirmation. If the runtime cannot perform a needed preview, record `ENVIRONMENT_LIMITATION` and do not treat that alone as a source-file defect.
- Titles, numbering, fonts, spacing, tables, signatures, dates, and page numbers are coherent.
- Evidence catalogs use the correct simple or complex table according to task needs.
- Final external versions do not include comments, tracked-change debris, internal notes, or unverified placeholders.
