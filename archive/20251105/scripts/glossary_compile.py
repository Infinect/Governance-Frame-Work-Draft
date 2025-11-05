#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Compile ToIP terms-definitions into a single glossary markdown file.

Input directory structure:
  docs/guideline/terms-definitions/*.md

Each term file format (ToIP Terms & Definitions style):
  [[def: primary term, synonym1, synonym2]]
  ~ Definition sentence(s) possibly with [[ref: other term]] markers
  ~ Source: [Label](URL)
  ~ Also known as: [[ref: alias1]], [[ref: alias2]]
  ~ See also: [[ref: related term]]
  ~ Mental model: [Label](URL)

Output file:
  docs/CD-01_glossary.md with front matter (title/date) and an
  alphabetized list of terms with sections: 用語 / 定義 / 出典 / 原語 / 適用注記

Notes:
  - We preserve ToIP definitions verbatim, but convert [[ref: X]] to inline code `X` for readability.
  - Multiple sources, aliases, and related entries are supported if present.
  - Synonyms are captured from the [[def: ...]] header and "Also known as" lines.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from datetime import datetime
import os
from pathlib import Path
import re
from typing import List, Dict, Optional


REF_PATTERN = re.compile(r"\[\[ref:\s*([^\]]+?)\s*\]\]")
DEF_HEADER_PATTERN = re.compile(r"^\s*\[\[def:\s*(.*?)\s*\]\]\s*$", re.IGNORECASE)


@dataclass
class TermEntry:
    canonical: str
    synonyms: List[str] = field(default_factory=list)
    definition: str = ""
    sources: List[str] = field(default_factory=list)  # raw markdown fragments
    see_also: List[str] = field(default_factory=list)
    also_known_as: List[str] = field(default_factory=list)
    mental_models: List[str] = field(default_factory=list)  # raw markdown links
    filename: str = ""

    def slug(self) -> str:
        # Basic slug suitable for GitHub anchors
        s = self.canonical.strip().lower()
        s = re.sub(r"[^a-z0-9\s\-_/]", "", s)
        s = s.replace("/", "-")
        s = re.sub(r"\s+", "-", s)
        s = re.sub(r"-+", "-", s).strip("-")
        return s or "term"


def parse_term_file(path: Path) -> Optional[TermEntry]:
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return None

    lines = text.splitlines()
    # Parse [[def: ...]] header
    header = None
    for line in lines:
        m = DEF_HEADER_PATTERN.match(line)
        if m:
            header = m.group(1)
            break
    if not header:
        return None

    # Split terms by comma; first is canonical
    terms = [t.strip() for t in header.split(",") if t.strip()]
    if not terms:
        return None
    canonical = terms[0]
    synonyms = [t for t in terms[1:]]

    # Extract definition: first ~ line that is not prefixed by known labels
    definition = ""
    sources: List[str] = []
    see_also: List[str] = []
    also_known_as: List[str] = []
    mental_models: List[str] = []

    def normalize_refs(s: str) -> str:
        # Replace [[ref: X]] with inline code `X`
        return REF_PATTERN.sub(lambda m: f"`{m.group(1).strip()}`", s).strip()

    for line in lines:
        l = line.strip()
        if not l.startswith("~"):
            continue
        content = l[1:].strip()
        if re.match(r"^(Source:)", content, re.IGNORECASE):
            # Keep raw markdown after label
            src = content.split(":", 1)[1].strip()
            if src:
                sources.append(src)
            continue
        if re.match(r"^(Also known as:)", content, re.IGNORECASE):
            rest = content.split(":", 1)[1]
            # Extract refs or plain terms split by commas
            refs = [r.strip() for r in re.split(r",|;", REF_PATTERN.sub(lambda m: m.group(1), rest)) if r.strip()]
            also_known_as.extend(refs)
            continue
        if re.match(r"^(See also:)", content, re.IGNORECASE):
            rest = content.split(":", 1)[1]
            refs = [r.strip() for r in re.split(r",|;", REF_PATTERN.sub(lambda m: m.group(1), rest)) if r.strip()]
            see_also.extend(refs)
            continue
        if re.match(r"^(Mental model:)", content, re.IGNORECASE):
            mm = content.split(":", 1)[1].strip()
            if mm:
                mental_models.append(mm)
            continue
        if re.match(r"^(Supporting definitions:)", content, re.IGNORECASE):
            # Skip section header; supporting details are kept in sources if they are links
            continue
        # First unlabelled ~ line is the main definition
        if not definition:
            definition = normalize_refs(content)

    entry = TermEntry(
        canonical=canonical,
        synonyms=synonyms,
        definition=definition,
        sources=sources,
        see_also=see_also,
        also_known_as=also_known_as,
        mental_models=mental_models,
        filename=path.name,
    )
    return entry


def collect_terms(input_dir: Path) -> List[TermEntry]:
    entries: List[TermEntry] = []
    for p in sorted(input_dir.glob("*.md")):
        try:
            entry = parse_term_file(p)
            if entry and entry.definition:
                entries.append(entry)
        except Exception as e:
            # Skip problematic files but continue
            print(f"Warning: failed to parse {p.name}: {e}")
    return entries


def write_glossary(entries: List[TermEntry], output_path: Path, title: str) -> None:
    today = datetime.now().strftime("%Y-%m-%d")
    lines: List[str] = []
    # Front matter
    lines.append("---")
    lines.append(f"title: {title}")
    lines.append(f"date: {today}")
    lines.append("---\n")

    lines.append(f"総用語数: {len(entries)}\n")

    # Simple TOC
    lines.append("## 目次")
    for e in entries:
        lines.append(f"- [{e.canonical}](#{e.slug()})")
    lines.append("")

    # Body
    for e in entries:
        lines.append(f"### {e.canonical}")
        lines.append("")
        # 用語 / 原語
        lines.append(f"- **用語**: {e.canonical}")
        lines.append(f"- **原語**: {e.canonical}")
        if e.synonyms or e.also_known_as:
            dedup_aliases = []
            for a in e.synonyms + e.also_known_as:
                if a and a not in dedup_aliases and a.lower() != e.canonical.lower():
                    dedup_aliases.append(a)
            if dedup_aliases:
                lines.append(f"- **別名**: {', '.join(dedup_aliases)}")
        if e.see_also:
            dedup_related = []
            for r in e.see_also:
                if r and r not in dedup_related and r.lower() != e.canonical.lower():
                    dedup_related.append(r)
            if dedup_related:
                lines.append(f"- **関連**: {', '.join(dedup_related)}")
        if e.mental_models:
            lines.append(f"- **参考図**: {'; '.join(e.mental_models)}")
        lines.append("")
        # 定義 (block quote)
        if e.definition:
            lines.append("> 定義: " + e.definition)
            lines.append("")
        # 出典
        if e.sources:
            lines.append("- **出典**:")
            for s in e.sources:
                lines.append(f"  - {s}")
        else:
            lines.append("- **出典**: (未指定)")
        # 適用注記 (placeholder for now)
        lines.append("- **適用注記**: ")
        # ファイル由来
        lines.append(f"- _source file_: `{e.filename}`")
        lines.append("")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Compile ToIP terms into CD-01 glossary")
    parser.add_argument("input_dir", help="Path to terms-definitions directory")
    parser.add_argument("output_file", help="Path to output markdown file")
    parser.add_argument("--title", default="CD-01 Glossary (ToIP準拠)", help="Title for the glossary document")
    args = parser.parse_args()

    input_dir = Path(args.input_dir)
    output_file = Path(args.output_file)
    if not input_dir.exists() or not input_dir.is_dir():
        raise SystemExit(f"Input directory not found: {input_dir}")

    entries = collect_terms(input_dir)
    # Sort alphabetically by canonical term (case-insensitive)
    entries.sort(key=lambda e: e.canonical.lower())

    write_glossary(entries, output_file, args.title)
    print(f"Wrote glossary with {len(entries)} terms to {output_file}")


if __name__ == "__main__":
    main()


