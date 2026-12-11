# Legal OS v0.8.13 verification

Executed on 2026-12-11 in the public release checkout, based on GitHub `main` after the release-document archive plus the published v0.8.8 content. Local environment: macOS arm64, Python 3.9.6. GitHub CI repeats the repository and bundled Skill commands with Python 3.12.

## Commands and results

- `python3 scripts/validate_public_surface.py`: **PASS**.
- `python3 scripts/validate_repo.py .`: **PASS**, including local-link checks for the archived release documents.
- `python3 scripts/validate_manifest.py .`: **PASS**.
- `python3 scripts/validate_routing_scenarios.py --manifest legalos.manifest.json --scenarios tests/fixtures/unified_intake_scenarios.json`: **PASS — 16 synthetic scenarios**.
- First-party research boundary checks for `cn-case-hub`, `cn-law-hub` and `cn-legal-research`: **PASS**.
- `./install.sh --dry-run` with a disposable target: **PASS — 15 Skills validated, no files changed**.
- `python3 -m unittest discover -s tests`: **147 passed**, including 5 new tests for the unregistered handoff, registered failure states, a requested paired catalogue, an explicit user template and the seven catalogue assets.
- Bundled Skill tests: contract **50 passed**, quality gate **75 passed**, Unified Intake **7 passed**.
- `PACKAGE_MANIFEST.json` and `SHA256SUMS.txt` were regenerated from the release tree; every listed checksum verifies against the files in this release.
- `git diff --check`: **PASS**.

## Release-boundary review

- Every file added or changed against `main` was checked against the intended scope and for private paths, credentials, personal-data patterns, matter and organisation names, and private package identifiers.
- The seven modified DOCX packages were compared with the published v0.8.8 originals. Only `word/document.xml` differs in each package; the other parts are byte-identical and every XML part still parses. None contains tracked changes or comment references.
- The license-boundary scan found no blocked third-party source, modified copy or signature in the release delta.

## Coverage and limits

The checks use repository assets and synthetic inputs. They cover the template resolver's decision branches, catalogue hashes, the 「此致」 indent in the six litigation templates and the format guide, and the references from each Skill entry point to the shared Office source policy. They do not establish real-matter legal accuracy, pagination or glyph rendering in a particular word processor, human section confirmation, filing, signing or external release completion.

The light DOCX check is verified as policy text and wiring. No document was rendered in a desktop application for this release.
