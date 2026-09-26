# Defect log: jgs-knowledge-packs

The hub is an index of the six sector repos, not a mint from jgs-sector-repo-template. The template's pack gates (validate_pack, check_overlap, check_release, and the rest) assume pack content, so none of them run here and no template gate failures can exist. The hub carries no pack content, validators, or orchestrator. This file records the hub's own checks and the v0.1.0 release, committed like every hub file so the status porcelain check stays meaningful.

BUILD_DATE: 2026-09-26

## Defects

None. The hub's own checks passed on their first run (Task 1, commit 7de07c9) and again on the release re-run below.

## Release

v0.1.0 (annotated, local, not pushed) tags the commit that introduces this log. The PASS receipt sha is recorded in the task report only, never committed here.

Checks at the release commit (all exit 0):

- `python scripts/check_links.py` prints `OK`: six repos, 11 pack and signpost names, six licence strings, six sector blurbs, and tag v0.1.0, all pinned and found in the index table
- `python -m py_compile scripts/check_links.py`
- `python ~/.zcode/scripts/prose_check.py README.md CONTRIBUTING.md NOTICE CHECKS.md .superpowers/defect-log.md`: 0 findings
- Fleet-description grep: one hit, README.md line 3, the intro's deliberate fleet description; exact command in the task report
- Licence-truth reads: each repo's `catalog.json` (content packs) or `PACK.yaml` (signposts) confirms its README Licence string; per-repo outputs in the task-2 report
- Fresh-clone simulation: clone of the hub path to an explicit temp target; README renders with the six-row table intact; `scripts/check_links.py` from the clone exits 0; LICENSE and CITATION.cff present and non-empty in the clone listing
- `git remote` prints nothing; `git status` porcelain output is empty at tag time
