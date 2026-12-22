# Publishing a ComStock Standard Dataset Release

The script adds the new release to the **Data** page table and its new measures to the
**Upgrade Measures** table. You review the result in a pull request before it goes live.

## In the browser (nothing to install)

1. On GitHub, create a branch from `main`, named for the release (for example `sdr_2026_1`).
2. If you have measure PDFs that are not on nlr.gov, upload them to `assets/files/` on that branch.
   (The crosswalk is downloaded from OEDI for you; see below.)
3. Go to **Actions > Add dataset release > Run workflow**. Pick your branch under
   "Use workflow from", then fill in:
   - the release (`2026_1`) and publication date (`Mar. 2027`)
   - the weather years: tick amy2018, amy2012, tmy3, or type others (such as `amy2020`)
     under "other weather years"
   - "manual crosswalk": leave unticked unless OEDI does not have the crosswalk yet
4. When it finishes, open a pull request from your branch into `main`.
5. Review the diff, click every new link, then merge.

If the run fails, its log has a line starting `ERROR:` that says what to fix.
The workflow appears in the Actions tab only after it has been merged into `main`.

## New measures

Found automatically: every measure with an upgrade id in the new release's crosswalk column
that is not yet on the Upgrade Measures page gets a row, titled from the crosswalk, with
"2026 Release 1" as its initial release and no documentation link ("expected soon").
Rows go with their own category (`env_`, `hvac_`, ...), and the categories keep the order they
have in the crosswalk. The run's log lists them. Crosswalk names can differ from the published titles (for example
`Code_Envelope`), so check each new row in the pull request.

To set a proper title, a documentation link or the pre-publication `+` marker up front, copy
`release_template.yml` to `release_tools/releases/2026_1.yml` on your branch and fill in
`new_measures` before running. Otherwise edit the rows after the run. The script warns if a
"new" measure already has upgrade ids in older releases, which would mean it is missing from
the page for another reason.

## On your computer

    pip install pyyaml
    python release_tools/add_release.py 2026_1 --publication-date "Mar. 2027" --weather amy2018,tmy3 --check
    python release_tools/add_release.py 2026_1 --publication-date "Mar. 2027" --weather amy2018,tmy3

Add `--manual-crosswalk` if needed. To redo a run, first restore `docs/data.md`,
`docs/upgrade_measures/upgrade_measures.md`, `docs/resources/resources.md` and `index.md`.

## Weather years

Each weather year becomes one column on the Data page, in the order amy2018, amy2012, tmy3,
then any others you type. The workflow's check boxes override the `datasets` list in the
optional release file, which is still used for per-dataset `data_viewer` settings. They also decide where
the crosswalk is downloaded from. If you tick none, the release file's list is used. On the
command line: `--weather amy2018,amy2012`.

## The measure crosswalk

By default the script downloads `measure_name_crosswalk.csv` from the release's folder on OEDI
(`.../<year>/comstock_<weather>_release_<number>/`, trying each chosen weather year in
order) and saves it as `assets/files/measure_name_crosswalk_<year>_<number>.csv`.

If it is not on OEDI yet, the run stops and says so. Add the CSV to `assets/files/` under that
name, then run again with **manual crosswalk** ticked (command line: `--manual-crosswalk`).

## Reference documentation PDF

Name it `comstock_reference_documentation_<year>_<number>.pdf` and put it in `assets/files/`
on a branch (not `main`). The **Add reference documentation** workflow then adds it to the
References table on the Resources page. Review the date, open a pull request and merge.
The release script does the same if the PDF is already there. GitHub's browser upload is
limited to 25 MB; push a larger file with git.

The "text version, by chapter" lists for AI agents change only after the BuildStock corpus
holds the new PDF. Once the corpus sync pull request is merged, create a branch from `main`
and run **Actions > Add reference documentation** on it.

On your computer: `python release_tools/add_reference_doc.py --check`, then without `--check`.

## Still done by hand

- Dataset notices and known-issue pages
- Release webinar recording and slides table
- Documentation links added after release: edit that measure's row, including the
  `corpus_text_link` cell

## Keep in mind: the BuildStock corpus

[buildstock-corpus](https://github.com/NatLabRockies/buildstock-corpus) reads this site's
`main` branch. Keep both tables as Markdown (no templates or data files), keep the measures
table's first three columns as ID, linked name and initial release, and do not rename or
delete old crosswalk CSVs.
