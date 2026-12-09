#!/usr/bin/env python3
"""Add a ComStock Standard Dataset Release to the website.

    python release_tools/add_release.py 2026_1 --publication-date "Mar. 2027" --weather amy2018,tmy3
        [--check] [--manual-crosswalk]

Edits, in place:
  docs/data.md                               one new column per weather year
  docs/upgrade_measures/upgrade_measures.md  one new row per new measure, crosswalk link
Then runs add_reference_doc.py, which does nothing if the reference PDF is not there yet.

Both tables stay plain Markdown on purpose. The BuildStock corpus reads them from the
Markdown source: it parses the measures table (id | linked name | initial release) and
removes Liquid tags from other pages, so a templated table would vanish from the corpus.

New measures are found automatically: every measure with an upgrade id in this release's
crosswalk column that is not yet on the Upgrade Measures page. Each gets a row titled from the
crosswalk, with no documentation link yet ("expected soon"). To set a title or link, or to mark
a pre-publication draft, add it under 'new_measures' in an optional release file,
release_tools/releases/<release>.yml. The same file can hold other settings (see
release_template.yml); everything on the command line takes priority.

Weather years: --weather (comma-separated, such as amy2018,amy2012,tmy3) decides which
datasets the release has, one table column each, in the order given. Without it, the
'datasets' list in the release file is used.

Crosswalk: by default measure_name_crosswalk.csv is downloaded from the release's folder
on the OEDI data lake and saved as assets/files/measure_name_crosswalk_<year>_<number>.csv.
If it is not on OEDI yet, add the CSV to assets/files/ under that name yourself and run
with --manual-crosswalk.

Nothing is written unless every check passes. --check runs the checks and writes nothing.
"""

import argparse
import csv
import re
import io
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import quote

import yaml

DATA_PAGE = "docs/data.md"
MEASURES_PAGE = "docs/upgrade_measures/upgrade_measures.md"
OEDI_PREFIX = "nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock"
OEDI_FILES = "https://oedi-data-lake.s3.amazonaws.com/" + OEDI_PREFIX
OEDI_VIEWER = "https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix="
DATA_VIEWER = "https://comstock.nlr.gov/dataviewer/?datasetName="
# Pattern used by 2025 Releases 2 and 3. Check each link by hand: naming has varied.
VIEWS = {
    "by_state": "by_state_vu",
    "by_puma_northeast": "by_state_ne_vu",
    "by_puma_midwest": "by_state_midwest_vu",
    "by_puma_south": "by_state_south_vu",
    "by_puma_west": "by_state_west_vu",
}
ID_RE = re.compile(r"\b[a-z]+_\d{4}\b")



class ReleaseError(Exception):
    pass


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        text = f.read()
    return text.replace("\r\n", "\n"), "\r\n" if "\r\n" in text else "\n"


def write(path, text, eol):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text.replace("\n", eol))


def cells(line):
    return line.strip()[1:-1].split("|")


# ---------------------------------------------------------------- release file

def load_release(root, release, publication_date=None):
    """Settings from release_tools/releases/<release>.yml if it exists, else just the id.
    `release` may also be the path of a release file."""
    release = str(release)
    if release.endswith((".yml", ".yaml")):
        path = Path(release)
    else:
        path = root / "release_tools" / "releases" / f"{release}.yml"
    spec = {}
    if path.is_file():
        spec = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        if not isinstance(spec, dict):
            raise ReleaseError(f"{path.name} is not a valid release file.")
    elif release.endswith((".yml", ".yaml")):
        raise ReleaseError(f"Release file not found: {release}")
    else:
        spec["release"] = release
    spec["release"] = str(spec.get("release") or "")
    if not re.fullmatch(r"\d{4}_\d+", spec["release"]):
        raise ReleaseError("The release must look like 2026_1.")
    if not release.endswith((".yml", ".yaml")) and spec["release"] != release:
        raise ReleaseError(f"{path.name} says release {spec['release']}, not {release}.")
    if publication_date:
        spec["publication_date"] = publication_date.strip()
    if not spec.get("publication_date"):
        raise ReleaseError("Give the publication date, for example \"Mar. 2027\" "
                           "(--publication-date, or the workflow form).")
    spec["datasets"] = spec.get("datasets") or []
    for ds in spec["datasets"]:
        if not re.fullmatch(r"amy\d{4}|tmy3", str(ds.get("weather", ""))):
            raise ReleaseError("Each dataset needs 'weather', such as amy2018 or tmy3.")
    for value in [spec["publication_date"]] + [
            m.get("title", "") for m in spec.get("new_measures") or []]:
        if "|" in str(value) or "\n" in str(value):
            raise ReleaseError(f"Text for a table cell cannot contain '|' or line breaks: {value!r}")
    return spec


# ------------------------------------------------------------------- crosswalk

def default_crosswalk_path(spec):
    return f"assets/files/measure_name_crosswalk_{spec['release']}.csv"


def oedi_crosswalk_urls(spec):
    year, num = spec["release"].split("_")
    return [f"{OEDI_FILES}/{year}/comstock_{ds['weather']}_release_{num}/measure_name_crosswalk.csv"
            for ds in spec["datasets"]]


def download_crosswalk(spec):
    """Bytes of measure_name_crosswalk.csv from OEDI: the first dataset folder that has it."""
    missing = []
    for url in oedi_crosswalk_urls(spec):
        try:
            with urllib.request.urlopen(url, timeout=60) as response:
                return response.read(), url
        except urllib.error.HTTPError as error:
            if error.code not in (403, 404):
                raise ReleaseError(f"OEDI returned HTTP {error.code} for {url}")
            missing.append(url)
        except (urllib.error.URLError, TimeoutError) as error:
            raise ReleaseError(f"Could not reach OEDI ({error}). Check the connection, or add "
                               f"the CSV to assets/files/ and use --manual-crosswalk.")
    raise ReleaseError(
        "The crosswalk was not found on OEDI:\n  " + "\n  ".join(missing)
        + f"\nIt may not be published yet. Add the CSV to {spec['crosswalk']} yourself and "
        "run again with --manual-crosswalk.")


def get_crosswalk(root, spec, manual):
    """(CSV bytes, text for the report). Manual: the file already in assets/files/."""
    path = root / spec["crosswalk"]
    if manual:
        if not path.is_file():
            raise ReleaseError(f"--manual-crosswalk: {spec['crosswalk']} is not in the repo. "
                               "Add it there, or run without the flag to download it from OEDI.")
        return path.read_bytes(), f"using {spec['crosswalk']}"
    raw, url = download_crosswalk(spec)
    if path.is_file() and path.read_bytes() != raw:
        note = f"downloaded from OEDI, replacing the different {spec['crosswalk']}"
    else:
        note = f"downloaded from OEDI to {spec['crosswalk']}"
    return raw, note


def read_crosswalk(spec, raw):
    """(measures in this release as {id: documentation name}, {id: earlier releases it is in},
    measure prefixes in the order the crosswalk lists them), from the crosswalk CSV."""
    year, num = spec["release"].split("_")
    try:
        rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline="")))
    except UnicodeDecodeError:
        raise ReleaseError("The crosswalk is not a UTF-8 CSV file.")
    if not rows or "measure_id" not in rows[0]:
        raise ReleaseError("The crosswalk has no 'measure_id' column; is it the right file?")
    pattern = re.compile(rf"^{year}.*release_{num}_upgrade_id$")
    columns = [c for c in rows[0] if c and pattern.match(c)]
    if not columns:
        raise ReleaseError(f"No '{year}..release_{num}_upgrade_id' column in the crosswalk.")
    order = []
    for row in rows:
        prefix = (row["measure_id"] or "").strip().split("_")[0]
        if prefix and prefix not in order:
            order.append(prefix)
    older = [c for c in rows[0] if c and c.endswith("_upgrade_id") and c not in columns]
    included, problems, earlier = {}, [], {}
    for row in rows:
        mid = (row["measure_id"] or "").strip()
        if mid and any((row[c] or "").strip() for c in older):
            earlier[mid] = [re.sub(r"^(\d{4})_.*release_(\d+)_upgrade_id$", r"\1_\2", c)
                            for c in older if (row[c] or "").strip()]
    for column in columns:
        used = {}
        for row in rows:
            mid, uid = (row["measure_id"] or "").strip(), (row[column] or "").strip()
            if mid and uid:
                if not re.fullmatch(r"[a-z]+_\d{4}", mid):
                    raise ReleaseError(f"Unexpected measure id in the crosswalk: {mid!r}")
                included[mid] = (row.get("measure_documentation_name") or "").strip()
                used.setdefault(uid, []).append(mid)
        for uid, mids in used.items():
            if len(mids) > 1:
                problems.append(f"  {column}: upgrade id {uid} is used by {', '.join(mids)}")
    if problems and not spec.get("allow_duplicate_upgrade_ids"):
        raise ReleaseError(
            "The crosswalk gives one upgrade id to several measures:\n" + "\n".join(problems)
            + "\nFix the CSV, or if intended set allow_duplicate_upgrade_ids: true.")
    return included, earlier, order


# ----------------------------------------------------------------- data page

def viewer_cell(ds, spec):
    setting = ds.get("data_viewer", "default")
    if setting in (None, False, "none"):
        return "*Not available for this release*"
    year, num = spec["release"].split("_")
    stem = f"vizstock_comstock_{ds['weather']}_r{num}_{year}_ts_"
    links = {name: DATA_VIEWER + stem + suffix for name, suffix in VIEWS.items()}
    if isinstance(setting, dict):
        unknown = set(setting) - set(VIEWS)
        if unknown:
            raise ReleaseError(f"Unknown data_viewer entries: {', '.join(sorted(unknown))}")
        links.update(setting)
    elif setting != "default":
        raise ReleaseError("data_viewer must be 'default', 'none', or a list of links.")
    return "<br>".join(f"[{n}]({u})" if u else f"Unavailable: {n}" for n, u in links.items())


def dataset_column(ds, spec, upgrade_count):
    year, num = spec["release"].split("_")
    weather = ds["weather"]
    folder = f"comstock_{weather}_release_{num}"
    lake = OEDI_VIEWER + quote(f"{OEDI_PREFIX}/{year}/{folder}/", safe="")
    label = "Typical Weather" if weather == "tmy3" else f"{weather[3:]} Weather"
    return {
        "": f"**ComStock Standard Dataset Release<br>{year} Release {num} - {label}**",
        "OEDI Name": f"{year}/{folder}",
        "Data Viewer": viewer_cell(ds, spec),
        "OEDI Data Lake": f"[OEDI Data Lake]({lake})",
        "Publication Date": str(spec["publication_date"]),
        "Release #": spec["release"],
        "Building Stock Represented": spec.get(
            "building_stock", "U.S. commercial sector circa 2018"),
        "Upgrades Available": str(upgrade_count),
        "Weather Year": f"[{weather}]({lake}{quote('weather/', safe='')})",
    }


def row_label(first_cell):
    text = re.sub(r"<sup>.*?</sup>", "", first_cell).replace("<br>", " ")
    return " ".join(text.replace("*", "").split())


def update_data_page(text, spec, upgrade_count):
    lines = text.split("\n")
    start = next((i for i, l in enumerate(lines)
                  if l.startswith("|") and "Dataset Release<br>" in l), None)
    if start is None:
        raise ReleaseError(f"Published Datasets table not found in {DATA_PAGE}.")
    end = start
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    columns = [dataset_column(ds, spec, upgrade_count) for ds in spec["datasets"]]
    names = [c["OEDI Name"] for c in columns]
    existing = [c.strip() for l in lines[start:end] for c in cells(l)]
    for name in names:
        if name in existing or names.count(name) > 1:
            raise ReleaseError(f"{name} is already in the table or listed twice.")
    width = len(cells(lines[start]))
    seen = set()
    for i in range(start, end):
        row = cells(lines[i])
        if len(row) != width:
            raise ReleaseError(f"{DATA_PAGE} line {i + 1} has {len(row)} cells, expected {width}.")
        if set("".join(row).strip()) <= set("-: "):
            new = ["---------"] * len(columns)
        else:
            label = row_label(row[0])
            if label not in columns[0]:
                raise ReleaseError(f"Unknown table row '{label}'. Update dataset_column() first.")
            seen.add(label)
            new = [f" {c[label]} " for c in columns]
        lines[i] = "|" + "|".join(row[:1] + new + row[1:]) + "|"
    if seen != set(columns[0]):
        raise ReleaseError(f"Table rows missing: {', '.join(sorted(set(columns[0]) - seen))}")
    return "\n".join(lines)


# ------------------------------------------------------------- measures page

def table_ids(lines):
    """measure id -> line number, from the first cell of the measures table."""
    found = {}
    for i, line in enumerate(lines):
        if line.startswith("|"):
            for mid in ID_RE.findall(line.split("|")[1]):
                found[mid] = i
    return found


def measure_row(root, measure, spec, ref_number):
    """(table row, reference definition or None)."""
    year, num = spec["release"].split("_")
    mid, title, doc = measure["id"], measure["title"].strip(), (measure.get("doc") or "").strip()
    reference, include = None, ""
    if not doc:
        link = f"{title}**"
    else:
        mark = "+" if measure.get("pre_publication") else ""
        if doc.startswith("https://"):
            if not doc.lower().endswith(".pdf") or any(c in doc for c in " ()|"):
                raise ReleaseError(f"{mid}: doc URL must end in .pdf, with no spaces or ( ) |.")
            link = f"[{title}]({doc}){mark}"
            include = f'{{% include corpus_text_link.html pdf="{doc.rsplit("/", 1)[1]}" %}}'
        elif not (root / doc).is_file():
            raise ReleaseError(f"{mid}: file not found: {doc}")
        elif doc.startswith("docs/upgrade_measures/") and doc.endswith(".md"):
            link = f"[{title}]({{{{site.baseurl}}}}{{% link {doc} %}}){mark}"
            include = f'{{% include corpus_text_link.html measure="{mid}" %}}'
        elif doc.startswith("assets/files/") and doc.lower().endswith(".pdf"):
            link = f"[{title}][{ref_number}]{mark}"
            reference = f"[{ref_number}]:../../{doc}"
            include = f'{{% include corpus_text_link.html pdf="{doc.rsplit("/", 1)[1]}" %}}'
        else:
            raise ReleaseError(f"{mid}: 'doc' must be an https PDF link, a PDF in assets/files/, "
                               "or a page in docs/upgrade_measures/.")
    return f"| {mid:<10} | {link} | {year} Release {num} | {include} |", reference


def update_measures_page(root, text, spec, included, earlier, order):
    """(new text, the measures added). `included` is {id: crosswalk name}."""
    lines = text.split("\n")
    on_page = table_ids(lines)

    def rank(mid):  # the crosswalk's category order; a category it lacks goes at the bottom
        prefix = mid.split("_")[0]
        return order.index(prefix) if prefix in order else len(order)

    overrides = {}
    for m in spec.get("new_measures") or []:
        if not m.get("id") or not ID_RE.fullmatch(m["id"]):
            raise ReleaseError(f"Each entry in new_measures needs a valid 'id': {m}")
        if m["id"] in overrides:
            raise ReleaseError(f"{m['id']} is listed twice in new_measures.")
        overrides[m["id"]] = m
    new_ids = sorted((set(included) - set(on_page)), key=lambda i: (rank(i), i))
    problems = []
    for mid in overrides:
        if mid in on_page:
            problems.append(f"{mid} in new_measures is already on the page.")
        elif mid not in included:
            problems.append(f"{mid} in new_measures is not in this release's crosswalk column.")
    new = []
    for mid in new_ids:
        m = dict(overrides.get(mid) or {})
        m["id"] = mid
        m["title"] = (m.get("title") or included[mid]).strip()
        if not m["title"]:
            problems.append(f"{mid} has no name in the crosswalk; give a title under new_measures.")
        elif "|" in m["title"]:
            problems.append(f"{mid}: the title cannot contain '|'.")
        new.append(m)
    if problems:
        raise ReleaseError("\n".join(problems))
    for m in new:
        if m["id"] in earlier:
            print(f"WARNING: {m['id']} is not on the page but has upgrade ids in earlier releases "
                  f"({', '.join(earlier[m['id']])}); its 'Initial Dataset Release' may be wrong.")

    refs = [int(n) for n in re.findall(r"^\[(\d+)\]:", text, re.MULTILINE)]
    next_ref = max(refs, default=1) + 1
    definitions = []
    for m in new:
        row, reference = measure_row(root, m, spec, next_ref)
        if reference:
            definitions.append(reference)
            next_ref += 1
        # After the last row of the same or an earlier category.
        rows_now = table_ids(lines)
        earlier_rows = [i for mid, i in rows_now.items() if rank(mid) <= rank(m["id"])]
        # None of this category or an earlier one yet: the new row goes first in the table.
        lines.insert(max(earlier_rows) + 1 if earlier_rows else min(rows_now.values()), row)

    text = "\n".join(lines)
    text, count = re.subn(r"^\[1\]:.*$", lambda _: f"[1]:../../{spec['crosswalk']}",
                          text, flags=re.MULTILINE)
    if count != 1:
        raise ReleaseError("Crosswalk link definition [1] not found on the measures page.")
    if definitions:
        text = text.rstrip("\n") + "\n" + "\n".join(definitions) + "\n"
    return text, new


# ------------------------------------------------------------------------ main

def apply_weather(spec, weather):
    """--weather decides the datasets; per-dataset settings in the release file are kept."""
    names = []
    for name in re.split(r"[,\s]+", (weather or "").strip().lower()):
        if name and not re.fullmatch(r"amy\d{4}|tmy3", name):
            raise ReleaseError(f"Weather '{name}' is not like amy2018, amy2012 or tmy3.")
        if name and name not in names:
            names.append(name)
    if names:
        existing = {str(ds.get("weather")): ds for ds in spec["datasets"]}
        spec["datasets"] = [existing.get(name, {"weather": name}) for name in names]
    if not spec["datasets"]:
        raise ReleaseError("No weather years chosen. Tick at least one (or use --weather), "
                           "or list 'datasets' in the release file.")


def run(root, release, check_only=False, manual_crosswalk=False, weather=None,
        publication_date=None):
    spec = load_release(root, release, publication_date)
    apply_weather(spec, weather)
    spec["crosswalk"] = spec.get("crosswalk") or default_crosswalk_path(spec)
    if not spec["crosswalk"].startswith("assets/files/") or not spec["crosswalk"].endswith(".csv"):
        raise ReleaseError("'crosswalk' must be a CSV in assets/files/.")
    raw, crosswalk_note = get_crosswalk(root, spec, manual_crosswalk)
    included, earlier, order = read_crosswalk(spec, raw)
    data, data_eol = read(root / DATA_PAGE)
    measures, measures_eol = read(root / MEASURES_PAGE)
    new_data = update_data_page(data, spec, len(included))
    new_measures, added = update_measures_page(root, measures, spec, included, earlier, order)
    if not check_only:
        if not manual_crosswalk:
            (root / spec["crosswalk"]).write_bytes(raw)
        write(root / DATA_PAGE, new_data, data_eol)
        write(root / MEASURES_PAGE, new_measures, measures_eol)
    verb = "Checks passed for" if check_only else "Added"
    print(f"{verb} ComStock {spec['release']}: {len(spec['datasets'])} dataset column(s), "
          f"{len(added)} new measure(s), "
          f"{len(included)} upgrades available. Crosswalk: {crosswalk_note}.")
    for m in added:
        print(f"  new: {m['id']}  {m['title']}  [{'documentation: ' + m['doc'] if m.get('doc') else 'no documentation link yet'}]")
    if added:
        print("New measure titles come from the crosswalk and have no documentation link: "
              "edit those rows when the documents are ready.")
    print("Before merging: click every Data Viewer and OEDI link in the new column(s), and add "
          "any dataset notices by hand.")
    if not check_only:
        import add_reference_doc  # imported here: it imports from this module
        add_reference_doc.run(root)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("release", help="release, such as 2026_1")
    parser.add_argument("--publication-date", help='as shown on the Data page, e.g. "Mar. 2027"')
    parser.add_argument("--check", action="store_true", help="validate only; write nothing")
    parser.add_argument("--weather", help="weather years in this release, comma-separated, "
                        "such as amy2018,amy2012,tmy3 (overrides 'datasets' in the release file)")
    parser.add_argument("--manual-crosswalk", action="store_true",
                        help="use the crosswalk already in assets/files/ instead of "
                             "downloading it from OEDI (for when OEDI does not have it yet)")
    args = parser.parse_args()
    try:
        run(Path(__file__).resolve().parent.parent, args.release, args.check,
            args.manual_crosswalk, args.weather, args.publication_date)
    except (ReleaseError, OSError, yaml.YAMLError) as error:
        sys.exit(f"ERROR: {error}")


if __name__ == "__main__":
    sys.modules.setdefault("add_release", sys.modules[__name__])
    main()
