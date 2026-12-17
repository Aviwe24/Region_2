# Job 7: clean up item names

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

## Not in this job
- The "Held back" tab lists 6 CGIS "download copy" items. Wait for the CGIS decision.
- The "Also found" tab lists 192 Esri sample map packages and 12 publishing files that are public. Hide them in a later clean-up job.
- Form layers ("_form") are left for the separate form job.
