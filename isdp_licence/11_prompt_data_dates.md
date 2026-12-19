# Job 11: show the real data date on public items

Why: job 10A (new pictures) set "Date updated" to 17 Dec 2026 on about 1,200 items, so pages now look newer than the data. Leading city portals show the data date, source and update frequency on every dataset.

Signed-out check from the cloud session, 19 Dec 2026, of isdp_publisher's 1,363 public items:
- None of the sampled layers record a last-edit date, so the portal can't supply the data date. It has to be written in.
- 991 descriptions mention a year, but that year may be a plan's horizon (for example "SDF 2040"), not the data date.
- 345 items have no year anywhere, and 259 have an empty or near-empty description.
- 729 are CSV and shapefile download copies. They take the date of their parent layer.

Prompt to paste:

> Job 11: data dates. Same method: backup, dry run, trial, then the rest, with an undo, and wait for my go at each step.
>
> 1. Read-only. For each public isdp_publisher item (layers, map and scene services, PDFs, maps and apps, not the CSV and shapefile download copies), find the best evidence of when the data or document was produced:
>    - a year or date in the title or description;
>    - for layers, the newest date in the data's own date fields, if any;
>    - for PDFs, the document's own creation date;
>    - the item's created date.
>
>    Put it in a spreadsheet: item, type, current description start, each piece of evidence, a proposed data date (month and year where known, otherwise the year), and a confidence (high, medium, low). Mark a plan's horizon year (like 2040) as not a data date. Don't guess: leave it blank if there's no evidence.
> 2. Propose one standard first line for descriptions: "Data date: <Month YYYY>. Source: <department>. Updated: <as needed / yearly / once-off>." Use the department from the item's tags or folder, and "once-off" for plans and reports.
> 3. Dry run: show the new first line for every item with a high or medium date. The download copies get the same line as their parent layer. Low and blank go on a separate list for me to send to the teams.
> 4. Trial on 5 items, then check signed out that their Data Hub pages show the line.
> 5. The rest in batches of 50, stopping at the first error.
>
> Change nothing until I say go at each step. Keep the rest of each description exactly as it is.
