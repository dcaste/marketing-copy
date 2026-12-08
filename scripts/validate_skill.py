#!/usr/bin/env python3
"""Validate marketing-copywriting skill structure, tables, links, and anti-slop rules."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "marketing-copywriting"
SKILL_MD = SKILL_DIR / "SKILL.md"
REF_DIR = SKILL_DIR / "references"
INDEX_MD = REF_DIR / "index.md"
GROUP_FILES = [REF_DIR / f"group-{g}.md" for g in ("a", "b", "c", "d", "e")]

ALLOWED_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
    "disable-model-invocation",
}

ALLOWED_FUNNEL_STAGES = {
    "Attraction",
    "Conversion",
    "Retention / Branding",
    "Attraction / Conversion",
    "Attraction / Branding",
    "Conversion / Retention",
    "Any",
}

ALLOWED_CHANNELS = {
    "headlines",
    "taglines",
    "slogans",
    "ads",
    "ctas",
    "email",
    "email subject lines",
    "social",
    "landing pages",
    "video",
    "audio",
    "ooh",
    "print",
    "packaging",
    "any",
}

ALLOWED_VISUAL = {"Yes", "No"}
ALLOWED_SENSITIVE = {"Safe", "Check", "Avoid"}

BANNED_BUZZWORDS = [
    "unlock",
    "elevate",
    "unleash",
    "seamless",
    "streamline",
    "supercharge",
    "revolutionize",
    "game-changer",
    "next-level",
    "empower",
    "leverage",
    "utilize",
    "crucial",
    "vibrant",
    "landscape",
    "showcase",
    "delve",
    "foster",
    "pivotal",
    "testament",
]

PREFAB_PHRASES = [
    "not just",
    "more than just",
    "fast-paced",
    "next level",
    "imagine a world",
]


def github_slug(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    return s


def parse_frontmatter(text: str, errors: list[str]) -> dict[str, object]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append("SKILL.md: missing YAML frontmatter block.")
        return {}
    raw = m.group(1)
    data: dict[str, object] = {}
    current_map: dict[str, str] | None = None
    current_key: str | None = None

    for lineno, line in enumerate(raw.splitlines(), 2):
        if not line.strip():
            continue
        if line.startswith("  ") and current_map is not None and current_key is not None:
            k, sep, v = line.strip().partition(":")
            if not sep:
                errors.append(f"SKILL.md:{lineno}: malformed nested metadata line: {line}")
                continue
            current_map[k.strip()] = v.strip().strip('"').strip("'")
            continue
        current_map = None
        current_key = None
        k, sep, v = line.partition(":")
        if not sep:
            errors.append(f"SKILL.md:{lineno}: malformed frontmatter line: {line}")
            continue
        key = k.strip()
        val = v.strip()
        if key not in ALLOWED_FRONTMATTER_KEYS:
            errors.append(f"SKILL.md:{lineno}: disallowed top-level frontmatter key '{key}' (move custom keys under metadata:).")
        if val == "":
            current_map = {}
            current_key = key
            data[key] = current_map
        else:
            data[key] = val.strip('"').strip("'")

    name = str(data.get("name", ""))
    if name != SKILL_DIR.name:
        errors.append(f"SKILL.md: frontmatter name '{name}' does not match directory '{SKILL_DIR.name}'.")
    desc = str(data.get("description", ""))
    if not desc or len(desc) > 1024:
        errors.append(f"SKILL.md: description must be non-empty and <= 1024 chars (got {len(desc)}).")
    if "metadata" in data and not isinstance(data["metadata"], dict):
        errors.append("SKILL.md: metadata must be a key-value mapping.")
    return data


def parse_group_entries(errors: list[str]) -> dict[int, dict[str, str]]:
    entries: dict[int, dict[str, str]] = {}
    expected_groups = {"a": "A", "b": "B", "c": "C", "d": "D", "e": "E"}

    for gpath in GROUP_FILES:
        if not gpath.exists():
            errors.append(f"Missing group reference file: {gpath.relative_to(ROOT)}")
            continue
        text = gpath.read_text(encoding="utf-8")
        gletter = expected_groups[gpath.stem.split("-")[1]]
        parts = re.split(r"(?m)^## (\d+)\. (.+)$", text)
        for idx in range(1, len(parts), 3):
            num = int(parts[idx])
            name = parts[idx + 1].strip()
            body = parts[idx + 2]
            if num in entries:
                errors.append(f"Duplicate technique #{num} ({name}) in {gpath.name}.")
                continue
            rule_m = re.search(r"^\*\*Rule:\*\*\s*(.+)$", body, re.M)
            risk_m = re.search(r"^\*\*Risk:\*\*\s*(.+)$", body, re.M)
            ex1_m = re.search(r"^1\.\s+(.+)$", body, re.M)
            ex2_m = re.search(r"^2\.\s+(.+)$", body, re.M)
            if not (rule_m and risk_m and ex1_m and ex2_m):
                errors.append(f"{gpath.name} #{num} ({name}): missing Rule, Risk, or 2 examples.")
                continue
            entries[num] = {
                "group": gletter,
                "file": gpath.name,
                "name": name,
                "slug": github_slug(f"{num}. {name}"),
                "rule": rule_m.group(1).strip(),
                "risk": risk_m.group(1).strip(),
                "ex1": ex1_m.group(1).strip(),
                "ex2": ex2_m.group(1).strip(),
            }

    if len(entries) != 63 or set(entries.keys()) != set(range(1, 64)):
        errors.append(f"Expected 63 techniques numbered 1..63 across group files, found {len(entries)}.")
    return entries


def validate_index(entries: dict[int, dict[str, str]], errors: list[str]) -> None:
    if not INDEX_MD.exists():
        errors.append(f"Missing index file: {INDEX_MD.relative_to(ROOT)}")
        return
    text = INDEX_MD.read_text(encoding="utf-8")

    # 1. TOC links
    toc_links = re.findall(r"^(\d+)\.\s+\[([^\]]+)\]\(([^)#]+)#([^)]+)\)", text, re.M)
    if len(toc_links) != 63:
        errors.append(f"index.md TOC: expected 63 links, found {len(toc_links)}.")
    for num_s, name, target_file, anchor in toc_links:
        num = int(num_s)
        entry = entries.get(num)
        if not entry:
            errors.append(f"index.md TOC #{num}: no matching entry in group files.")
            continue
        if name != entry["name"]:
            errors.append(f"index.md TOC #{num}: name '{name}' != '{entry['name']}'.")
        if target_file != entry["file"]:
            errors.append(f"index.md TOC #{num}: file '{target_file}' != '{entry['file']}'.")
        if anchor != entry["slug"]:
            errors.append(f"index.md TOC #{num}: anchor '#{anchor}' != '#{entry['slug']}'.")

    # 2. Quick reference & Usage guide tables
    section = None
    qref_nums: list[int] = []
    usage_nums: list[int] = []

    for lineno, line in enumerate(text.splitlines(), 1):
        if line.startswith("## Quick reference table"):
            section = "qref"
            continue
        if line.startswith("## Usage guide"):
            section = "usage"
            continue
        if line.startswith("**General combination rules"):
            section = None
            continue
        if not line.startswith("|") or line.startswith("| #") or line.startswith("|---"):
            continue
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cols or not cols[0].isdigit():
            continue
        num = int(cols[0])
        entry = entries.get(num)
        if not entry:
            errors.append(f"index.md:{lineno}: unknown technique #{num}.")
            continue

        if section == "qref":
            if len(cols) != 4:
                errors.append(f"index.md:{lineno}: Quick ref row must have 4 columns, got {len(cols)}.")
                continue
            qref_nums.append(num)
            _, grp, name, rule = cols
            if grp != entry["group"]:
                errors.append(f"index.md:{lineno}: Quick ref #{num} group '{grp}' != '{entry['group']}'.")
            if name != entry["name"]:
                errors.append(f"index.md:{lineno}: Quick ref #{num} name '{name}' != '{entry['name']}'.")
            if not rule:
                errors.append(f"index.md:{lineno}: Quick ref #{num} empty golden rule.")

        elif section == "usage":
            if len(cols) != 7:
                errors.append(f"index.md:{lineno}: Usage guide row must have 7 columns, got {len(cols)}.")
                continue
            usage_nums.append(num)
            _, name, stage, channels, visual, sensitive, risk = cols
            if name != entry["name"]:
                errors.append(f"index.md:{lineno}: Usage guide #{num} name '{name}' != '{entry['name']}'.")
            if stage not in ALLOWED_FUNNEL_STAGES:
                errors.append(f"index.md:{lineno}: Usage guide #{num} invalid Funnel stage '{stage}'.")
            ch_tokens = [c.strip().lower() for c in channels.split(",") if c.strip()]
            if not ch_tokens:
                errors.append(f"index.md:{lineno}: Usage guide #{num} empty Ideal channel.")
            for tok in ch_tokens:
                if tok not in ALLOWED_CHANNELS:
                    errors.append(f"index.md:{lineno}: Usage guide #{num} invalid Ideal channel '{tok}'.")
            if visual not in ALLOWED_VISUAL:
                errors.append(f"index.md:{lineno}: Usage guide #{num} invalid Visual only '{visual}'.")
            if sensitive not in ALLOWED_SENSITIVE:
                errors.append(f"index.md:{lineno}: Usage guide #{num} invalid Sensitive sectors '{sensitive}'.")
            if risk != entry["risk"]:
                errors.append(
                    f"index.md:{lineno}: Usage guide #{num} Risk mismatch:\n  index: {risk}\n  entry: {entry['risk']}"
                )

    if qref_nums != list(range(1, 64)):
        errors.append(f"index.md Quick reference table must cover 1..63 in order (got {len(qref_nums)} rows).")
    if usage_nums != list(range(1, 64)):
        errors.append(f"index.md Usage guide must cover 1..63 in order (got {len(usage_nums)} rows).")


def validate_style_and_antislop(errors: list[str]) -> None:
    files = [SKILL_MD, INDEX_MD, *GROUP_FILES, ROOT / "README.md", ROOT / "CONTEXT.md"]
    for path in files:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        if not text.endswith("\n"):
            errors.append(f"{rel}: missing trailing newline.")
        if text.rstrip().endswith("---"):
            errors.append(f"{rel}: dangling horizontal rule '---' at end of file.")

        for lineno, line in enumerate(text.splitlines(), 1):
            # Allow explicit rule definitions in SKILL.md Anti-slop section
            if path == SKILL_MD and (
                "**No AI buzzwords.**" in line
                or "**No prefabricated AI phrasing.**" in line
                or "**No em dashes.**" in line
            ):
                continue
            if "—" in line or "–" in line:
                errors.append(f"{rel}:{lineno}: forbidden em/en dash.")
            if " - " in line and not line.strip().startswith("|") and not line.strip().startswith("-"):
                errors.append(f"{rel}:{lineno}: forbidden hyphen used as dash.")
            for bw in BANNED_BUZZWORDS:
                if re.search(rf"\b{re.escape(bw)}\b", line, re.I):
                    errors.append(f"{rel}:{lineno}: banned AI buzzword '{bw}'.")
            for ph in PREFAB_PHRASES:
                if ph in line.lower():
                    if path == GROUP_FILES[4] and 'Never use "not just."' in line:
                        continue
                    errors.append(f"{rel}:{lineno}: banned prefabricated phrase '{ph}'.")


def main() -> int:
    errors: list[str] = []
    skill_text = SKILL_MD.read_text(encoding="utf-8")
    parse_frontmatter(skill_text, errors)
    entries = parse_group_entries(errors)
    validate_index(entries, errors)
    validate_style_and_antislop(errors)

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("VALIDATION PASSED: 63 techniques, closed vocabularies, links, frontmatter, and anti-slop checks clean.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
