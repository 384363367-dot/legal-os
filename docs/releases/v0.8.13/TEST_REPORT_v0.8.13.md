# Legal OS v0.8.13 verification

Executed on 2026-12-11 in the public release checkout, based on the v0.8.13 first edition on GitHub `main` plus the generic changes completed in the private line between 2026-11-30 and 2026-12-02. Local environment: macOS arm64, Python 3.9.6. GitHub CI repeats the repository and bundled Skill commands with Python 3.12.

This report covers the same-day revised edition, which replaces the first edition published at 11:17 China Standard Time.

## Commands and results

- `python3 scripts/validate_public_surface.py`: **PASS**.
- `python3 scripts/validate_repo.py .`: **PASS**, including local-link checks for the archived release documents.
- `python3 scripts/validate_manifest.py .`: **PASS**.
- `python3 scripts/validate_routing_scenarios.py --manifest legalos.manifest.json --scenarios tests/fixtures/unified_intake_scenarios.json`: **PASS — 16 synthetic scenarios**.
- First-party research boundary checks for `cn-case-hub`, `cn-law-hub` and `cn-legal-research`: **PASS**.
- `./install.sh --dry-run` with a disposable target: **PASS — 15 Skills validated, no files changed**.
- `python3 -m unittest discover -s tests`: **148 passed**, including 6 tests for the unregistered handoff, registered failure states, a requested paired catalogue, an explicit user template, the 「此致」 indent in the seven litigation assets and their Format A title, body and margins.
- Bundled Skill tests: contract **51 passed**, including the preserved line-break revision pair; quality gate **75 passed**; Unified Intake **7 passed**.
- `PACKAGE_MANIFEST.json` and `SHA256SUMS.txt` were regenerated from the release tree; every listed checksum verifies against the files in this release.
- `git diff --check`: **PASS**.

## Release-boundary review

- Every file added or changed against the first edition was checked against the intended scope and for private paths, credentials, personal-data patterns, matter and organisation names, and private package identifiers.
- Twelve Office files were replaced by their Format A editions. The six litigation templates keep their text unchanged, and the litigation format guide keeps the on-demand evidence-catalogue rule. Each package opens, every XML part parses, and none contains tracked changes, comments, custom XML, media or embedded fonts. Author metadata is set to Legal OS.
- The license-boundary scan found no blocked third-party source, modified copy or signature in the release delta.

## Coverage and limits

The checks use repository assets and synthetic inputs. They cover the template resolver's decision branches, catalogue hashes, the Format A layout of the registered litigation templates, the 「此致」 indent, the preserved non-text revision pair and the references from each Skill entry point to the shared Office source policy. They do not establish real-matter legal accuracy, pagination or glyph rendering in a particular word processor, human section confirmation, filing, signing or external release completion.

The light DOCX check is verified as policy text and wiring. No document was rendered in a desktop application for this release.
