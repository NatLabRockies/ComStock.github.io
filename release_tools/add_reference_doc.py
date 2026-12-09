#!/usr/bin/env python3
"""List new ComStock reference documentation PDFs on the website. Safe to run any time.

    python release_tools/add_reference_doc.py [--date "Mar. 2027"] [--check]

Looks for assets/files/comstock_reference_documentation_<year>_<number>.pdf and:

  1. Adds a row to the References table (docs/resources/resources.md) for a PDF newer than
     every one listed there, once the Data page lists that release's datasets.
  2. Once the BuildStock corpus holds the newest listed PDF (_data/corpus_index.json),
     points the "text version, by chapter" lists and the file size on the home and
     Resources pages at it. Before then they would print nothing, so they are left alone.

If there is nothing to do, nothing changes.
"""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

from add_release import DATA_PAGE, ReleaseError, cells, read, row_label, write

RESOURCES_PAGE = "docs/resources/resources.md"
HOME_PAGE = "index.md"
CORPUS_INDEX = "_data/corpus_index.json"
NAME_RE = re.compile(r"comstock_reference_documentation_(\d{4})_(\d+)\.pdf")
TABLE_HEADER = "| Reference Documentation Version"
CHAPTERS_RE = re.compile(r'(\{% include corpus_chapters\.html pdf=")([^"]+)(" size=")([^"]+)(" %\})')
MONTHS = ["Jan.", "Feb.", "March", "April", "May", "June",
          "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."]


def release_key(name):
    year, num = NAME_RE.fullmatch(name).groups()
    return int(year), int(num)


def datasets_by_release(data_page):
    """release ('2026_1') -> OEDI names, from the Published Datasets table."""
    rows = {}
    for line in data_page.split("\n"):
        if line.startswith("|"):
            row = cells(line)
            label = row_label(row[0])
            if label in ("OEDI Name", "Release #"):
                rows.setdefault(label, [c.strip() for c in row[1:]])
    if set(rows) != {"OEDI Name", "Release #"}:
        raise ReleaseError(f"'OEDI Name' and 'Release #' rows not found in {DATA_PAGE}.")
    found = {}
    for release, name in zip(rows["Release #"], rows["OEDI Name"]):
        found.setdefault(release, []).append(name)
    # amy2018 first, as in earlier rows of the References table.
    return {r: sorted(n, key=lambda x: ("amy2018" not in x, x)) for r, n in found.items()}


def add_rows(root, resources, data_page, date):
    lines = resources.split("\n")
    header = next((i for i, l in enumerate(lines) if l.startswith(TABLE_HEADER)), None)
    if header is None:
        raise ReleaseError(f"Reference documentation table not found in {RESOURCES_PAGE}.")
    end = header
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    listed = {m.group(0) for l in lines[header:end] for m in NAME_RE.finditer(l)}
    newest = max((release_key(n) for n in listed), default=(0, 0))
    present = sorted((p.name for p in (root / "assets/files").iterdir()
                      if NAME_RE.fullmatch(p.name)), key=release_key)
    datasets = datasets_by_release(data_page)
    messages = []
    for name in present:
        if name in listed or release_key(name) <= newest:
            continue
        year, num = release_key(name)
        names = datasets.get(f"{year}_{num}")
        if not names:
            messages.append(f"Skipped {name}: the Data page has no {year}_{num} datasets yet.")
            continue
        row = (f"| [ComStock Reference Documentation: {year} Release {num}]"
               f"({{{{  site.baseurl  }}}}{{% link assets/files/{name} %}})"
               f'{{% include corpus_text_link.html pdf="{name}" before=" (" after=")" %}}'
               f" | {date} | {'<br>'.join(names)} |")
        lines.insert(header + 2, row)  # newest first
        listed.add(name)
        messages.append(f"Added {name} to the References table, dated {date} (check the date).")
    top = max(listed, key=release_key, default=None)
    return "\n".join(lines), top, messages


def switch_chapters(root, pages, newest):
    """Point the chapter lists at `newest`, if the corpus has it."""
    path = root / CORPUS_INDEX
    if not newest or not path.is_file():
        return []
    documents = json.loads(path.read_text(encoding="utf-8")).get("documents", [])
    current = {m.group(2) for text in pages.values() for m in CHAPTERS_RE.finditer(text)}
    if current <= {newest}:
        return []
    if not any(str(d.get("publication_url", "")).endswith("/" + newest) for d in documents):
        return [f"Chapter lists left as they are: the corpus does not have {newest} yet. "
                "Run this again after the corpus sync is merged."]
    pdf = root / "assets/files" / newest
    size = f"{pdf.stat().st_size / 1e6:.1f} MB"
    for page, text in pages.items():
        for old_size in {m.group(4) for m in CHAPTERS_RE.finditer(text)}:
            text = text.replace(f"(a {old_size} PDF)", f"(a {size} PDF)")
        pages[page] = CHAPTERS_RE.sub(
            lambda m: m.group(1) + newest + m.group(3) + size + m.group(5), text)
    return [f"Chapter lists now point to {newest} ({size})."]


def run(root, date=None, check_only=False):
    today = datetime.date.today()
    date = date or f"{MONTHS[today.month - 1]} {today.year}"
    if "|" in date or "\n" in date:
        raise ReleaseError("The date cannot contain '|' or line breaks.")
    originals = {p: read(root / p) for p in (RESOURCES_PAGE, HOME_PAGE)}
    pages = {p: text for p, (text, _) in originals.items()}
    data_page, _ = read(root / DATA_PAGE)
    pages[RESOURCES_PAGE], newest, messages = add_rows(
        root, pages[RESOURCES_PAGE], data_page, date)
    messages += switch_chapters(root, pages, newest)
    changed = [p for p in pages if pages[p] != originals[p][0]]
    if not check_only:
        for page in changed:
            write(root / page, pages[page], originals[page][1])
    for message in messages or ["Reference documentation: nothing to do."]:
        print(("(check only) " if check_only else "") + message)
    return changed


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--date", help='release date as shown, e.g. "Mar. 2027"')
    parser.add_argument("--check", action="store_true", help="report only; write nothing")
    args = parser.parse_args()
    try:
        run(Path(__file__).resolve().parent.parent, args.date, args.check)
    except (ReleaseError, OSError, ValueError) as error:
        sys.exit(f"ERROR: {error}")


if __name__ == "__main__":
    main()
