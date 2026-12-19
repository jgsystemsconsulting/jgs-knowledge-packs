#!/usr/bin/env python3
"""Assert README fleet index table matches pinned hub strings."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"

REPOS = [
    "jgs-med-device-knowledge-packs",
    "jgs-aviation-knowledge-packs",
    "jgs-uk-defence-knowledge-packs",
    "jgs-automotive-knowledge-packs",
    "jgs-nuclear-knowledge-packs",
    "jgs-sector-signposts",
]

SECTORS = [
    "Medical devices: FDA software guidance as agent-readable reference notes",
    "Aviation: FAA order 8110.49 plus an avionics standards signpost",
    "UK defence: JSP 815 safety system procedures under OGL",
    "Automotive: NHTSA cybersecurity, ADS 2.0, and FMVSS landscape",
    "Nuclear: NRC software-assurance regulatory guides and BTP 7-14",
    "Rail, space, and maritime standards signposts (pointers only)",
]

PACKS_CELLS = [
    "fda-med-device",
    "faa-8110-49, avionics-signpost",
    "jsp-815",
    "nhtsa-vehicle, automotive-signpost, functional-safety-signpost",
    "nrc-nuclear",
    "rail-signpost, space-signpost, maritime-signpost",
]

LICENCES = [
    "Public Domain (US Government work)",
    "Public Domain (US Government work) + MPL-2.0 signpost",
    "Open Government Licence v3.0",
    "Public Domain (US Government work) + MPL-2.0 signposts",
    "Public Domain (US Government work)",
    "MPL-2.0 (signposts)",
]

PACK_NAMES = [
    "fda-med-device",
    "faa-8110-49",
    "jsp-815",
    "nhtsa-vehicle",
    "nrc-nuclear",
    "avionics-signpost",
    "automotive-signpost",
    "functional-safety-signpost",
    "rail-signpost",
    "space-signpost",
    "maritime-signpost",
]

TAG = "v0.1.0"
HEADER_PREFIX = "| Repo | Sector |"


def cells(line: str) -> list[str]:
    parts = [p.strip() for p in line.strip().strip("|").split("|")]
    return parts


def main() -> int:
    findings: list[str] = []
    text = README.read_text(encoding="utf-8")
    lines = text.splitlines()

    header_i = next((i for i, ln in enumerate(lines) if ln.startswith(HEADER_PREFIX)), None)
    if header_i is None:
        findings.append(f"index table header starting {HEADER_PREFIX!r} not found")
        print("FAIL")
        for f in findings:
            print(f"- {f}")
        return 1

    # skip separator row; collect data rows until blank or non-table
    data: list[str] = []
    for ln in lines[header_i + 1 :]:
        s = ln.strip()
        if not s.startswith("|"):
            break
        # separator like |---|
        body = s.strip("|").replace("-", "").replace(":", "").replace("|", "").strip()
        if body == "":
            continue
        data.append(ln)

    if len(data) != 6:
        findings.append(f"expected 6 data rows, got {len(data)}")

    table_blob = "\n".join(data)

    for i, repo in enumerate(REPOS):
        if i >= len(data):
            findings.append(f"missing row for {repo}")
            continue
        cols = cells(data[i])
        if len(cols) < 5:
            findings.append(f"row {i} ({repo}): expected >=5 cells, got {len(cols)}")
            continue
        expected_repo = f"[{repo}](https://github.com/systems-researcher/{repo})"
        if cols[0] != expected_repo:
            findings.append(f"row {i} Repo: got {cols[0]!r}, want {expected_repo!r}")
        if cols[1] != SECTORS[i]:
            findings.append(f"row {i} Sector: got {cols[1]!r}, want {SECTORS[i]!r}")
        if cols[2] != PACKS_CELLS[i]:
            findings.append(f"row {i} Packs: got {cols[2]!r}, want {PACKS_CELLS[i]!r}")
        if cols[3] != LICENCES[i]:
            findings.append(f"row {i} Licence: got {cols[3]!r}, want {LICENCES[i]!r}")
        if cols[4] != TAG:
            findings.append(f"row {i} Release: got {cols[4]!r}, want {TAG!r}")

    for name in PACK_NAMES:
        if name not in table_blob:
            findings.append(f"pack/signpost name missing from table: {name}")

    for repo in REPOS:
        url = f"https://github.com/systems-researcher/{repo}"
        if url not in table_blob:
            findings.append(f"GitHub URL missing from table: {url}")

    if findings:
        print("FAIL")
        for f in findings:
            print(f"- {f}")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
