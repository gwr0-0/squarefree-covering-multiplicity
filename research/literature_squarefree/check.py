#!/usr/bin/env python3
"""Structural checks for the 2026-12-26 squarefree literature search package.

This checks the query/source logs and the report's local-file links. It does not
re-query the network and does not certify absence of prior work.
"""
from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name: str, delimiter: str = "\t") -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter=delimiter))


def main() -> None:
    q = rows("QUERIES.tsv")
    assert q, "empty QUERIES.tsv"
    assert list(q[0]) == ["qid", "source", "query", "status", "returned", "total", "url", "notes"]
    assert len(q) == 211, len(q)
    assert len({r["qid"] for r in q}) == len(q)
    assert all(r["query"].strip() for r in q)
    counts = Counter(r["source"] for r in q)
    expected = {
        "arXiv API": 79,
        "Crossref API": 40,
        "zbMATH Open API": 22,
        "OpenAlex API": 3,
        "GitHub API": 5,
        "web_search provider": 62,
    }
    assert counts == expected, counts
    for r in q:
        if r["source"] == "web_search provider":
            assert r["status"] == "searched"
        else:
            assert r["status"] == "ok", (r["qid"], r["status"])
            assert r["returned"].isdigit(), r
    print(f"[PASS] query log: {len(q)} query groups across {len(counts)} sources")

    s = rows("SOURCES.tsv")
    assert s, "empty SOURCES.tsv"
    assert list(s[0]) == ["sid", "authors", "year", "title", "venue_status", "identifier", "url", "kind", "evidence", "relation"]
    assert len({r["sid"] for r in s}) == len(s)
    assert len({r["url"] for r in s}) == len(s)
    required = {"S04", "S05", "S06", "S07", "S08", "S09", "S14", "S17", "S19", "S20", "S21", "S29"}
    assert required <= {r["sid"] for r in s}
    for r in s:
        for key in ("authors", "year", "title", "venue_status", "identifier", "url", "kind", "evidence", "relation"):
            assert r[key].strip(), (r["sid"], key)
        assert r["url"].startswith(("https://", "http://")), r
    print(f"[PASS] curated sources: {len(s)} rows")

    report = (HERE / "REPORT.md").read_text(encoding="utf-8")
    for needle in ("2104.00602", "2507.16135", "2611.15110", "2611.36338", "2212.01299", "[searched]", "[open]"):
        assert needle in report, needle
    assert "/Users/" not in report
    assert "p\\ge?" not in report and "S12" not in report
    # Check relative local markdown links (drop #fragment and query).
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", report):
        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target or re.match(r"^(https?://|mailto:)", target):
            continue
        assert (HERE / target).exists(), target
    print(f"[PASS] report: {len(report.splitlines())} lines, local links resolved")
    print("LITERATURE CHECK: PASS")


if __name__ == "__main__":
    main()
