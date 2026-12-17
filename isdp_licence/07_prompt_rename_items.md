# Job 7: clean up item names, and hide 209 items

## Before you start
1. Make a folder: `LocalWork\isdp_licence\job7`.
2. Copy `ISDP_item_names_2026-12-17.xlsx` into it.
3. On the Renames tab (211 rows), read "Proposed title". All rows start as Y.
   - Change a row to N if you don't want it renamed.
   - Type your own wording in "Your title" if you prefer it.
4. Save. Open Claude Code in `job7` and paste the prompt below.

## Prompt to paste into Claude Code

> I manage the City of Johannesburg ISDP portal (https://isdp.joburg.org.za/portal). This is job 7: renaming item titles. In this folder is ISDP_item_names_2026-12-17.xlsx. On the "Renames" tab, use only rows where "Approved? (Y/N)" = "Y". The new title is "Your title (optional)" if it is filled in, otherwise "Proposed title". Use the Item ID column.
>
> Write and run a Python script with the ArcGIS API for Python that:
> 1. Signs in with `GIS("pro")`. Never ask for, save or print a password.
> 2. For each approved row, reads the item's current title and saves it to `backup_titles.csv`.
> 3. Skips and reports any item whose current title no longer matches "Current title" in the sheet (someone changed it).
> 4. Changes the title only, using `item.update(item_properties={"title": new})`. It changes nothing else: no URLs, sharing, tags, descriptions or data.
> 5. Writes `log.csv` (item ID, old title, new title, result) and `undo.py` that puts the old titles back.
>
> Steps: first a DRY RUN (change nothing, show a summary and any skipped rows). Wait for me. Then a trial on 5 items: the 2 floodlines and 3 Gauteng live layers. Check them signed out on the Data Hub. Wait for me. Then the rest.
>
> At the end, give me a short summary to paste back to my other Claude session: counts renamed, skipped (with reason) and errors.

## Part B: hide 209 items (same folder, after part A)

The "Hide now" tab has 210 rows. 209 are Y:
- 5 CGIS download copies
- 12 publishing files
- 192 Esri sample map packages

Townships (download copy) is N: the public SPMS Viewer pop-up uses it.

> Part B. On the "Hide now" tab, take rows with "Approved? (Y/N)" = "Y". Same method as job 5: back up sharing, a dry run, change public to organisation only keeping groups, nothing deleted, a log and an undo.py.
>
> Two extra things:
> (1) The Data Hub site page (item a6541df8fcc44a46a75c4cdb934d80db) links to the 5 CGIS download copies. In the dry run, show me each sentence with such a link and propose new wording, for example "Download copies of CGIS data are not available yet; view the data in the map." Back up the page first, and change it only when I approve, in the same step as hiding the copies.
> (2) The esri_nav items need an admin account. If you can't change them, report that; don't try another way.
>
> Do the trial on 5 items: 1 publishing file, 2 Esri packages, Regions (download copy) and Wards 2021 (download copy), with the page wording change. Check signed out, and wait for my go before the rest.

## Not in this job
- Townships (download copy): hide it after the SPMS Viewer pop-up stops using it. Ask owner 10118134 to point the pop-up at another layer.
- Form layers ("_form") wait for the separate form job.
