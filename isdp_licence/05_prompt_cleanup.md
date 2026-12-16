# Job 5: the clean-up (hide 77 items from the public)

## Before you start (5 minutes)

1. Make a folder: `LocalWork\isdp_licence\job5`.
2. Copy `ISDP_cleanup_list_2026-12-16.xlsx` into it.
3. Open it. On the "Clean-up list" tab, filter Action = Hide and Confidence = High (77 rows).
4. Look down the list. Put **Y** in "Approved? (Y/N)" for each row you agree with. Put N and a comment for any you want to keep.
   - 64 unused placeholder images
   - 9 form layers anyone can edit without logging in (all empty, not used by any page)
   - 3 draft form templates
   - 1 Esri sample layer (SampleWorldCities)
5. Save and close the spreadsheet.
6. Open Claude Code in the `job5` folder and paste the prompt below.

## Prompt to paste into Claude Code

> I manage the City of Johannesburg ISDP portal (https://isdp.joburg.org.za/portal). This is job 5 in my ISDP work. In this folder is ISDP_cleanup_list_2026-12-16.xlsx. On the "Clean-up list" tab, use only rows where Action = "Hide", Confidence = "High" and "Approved? (Y/N)" = "Y". Use the Item ID column.
>
> Write and run a Python script with the ArcGIS API for Python that:
>
> 1. Signs in with `GIS("pro")` (my ArcGIS Pro sign-in). Never ask for, save or print a password.
> 2. For each approved item, reads its current sharing (public, organisation, groups) and saves it to `backup_sharing.csv`.
> 3. For the 9 form layers (Category = "Form layer open to public editing"), also saves their current capabilities to the backup, then turns off editing (capabilities = "Query") **before** unsharing, so they are closed even if unsharing fails. Do not delete any data.
> 4. Changes each item from public to organisation only. Keep existing group sharing. Do not delete anything.
> 5. Skips and reports any item that: is not found, is no longer public, or is now used by a Hub page or web map.
> 6. Writes `log.csv` with title, item ID, before, after and result.
> 7. Writes `undo.py` that puts sharing and capabilities back from the backup.
>
> Steps: first a DRY RUN (change nothing, show me a summary). Then wait for me. Then a trial on 5 items (1 form layer, 1 template, 3 images) and check them signed out. Then wait for me. Then the rest.
>
> At the end, give me a short summary I can paste back to my other Claude session: counts changed, skipped (with reason), errors, and the item IDs.

## After

Paste the summary back to Claude (the cloud session). It will check signed out that the 77 items are no longer public.

Then the next jobs:
- Job 6: the 25 "Hide, Medium" rows and the 123 "Decide" rows. Review them in the spreadsheet first; same prompt, different filter.
- Job 7: topics (see "Next: setting topics" in the action plan).
- Job 8: CC BY notice on group 1 items, after the legal check.
