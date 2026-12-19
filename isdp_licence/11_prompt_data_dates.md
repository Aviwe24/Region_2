# Job 11: data date, custodian, update frequency and licence on every public dataset

Why: the best-practice study found that leading city portals (DC, London, Toronto, Singapore) show four facts on every dataset: when the data dates from, who looks after it, how often it's updated, and its licence. ISDP shows none of them. Job 10A also set "Date updated" to 17 Dec 2026 on about 1,200 items, so pages look newer than their data.

Signed-out check from the cloud session, 19 Dec 2026, of isdp_publisher's 1,363 public items:
- None of the sampled layers record a last-edit date, so the data date has to be written in.
- 991 descriptions mention a year, but it may be a plan's end year ("SDF 2040"), not the data date.
- 345 items have no year anywhere, and 259 have an empty or near-empty description.
- 729 are CSV and shapefile download copies. They take their parent layer's values.

Where each fact goes (ArcGIS has a field for two of them):
- Data date, custodian and update frequency: one standard first line in the description.
- Custodian, again as the credit: the item's "Credits (Attribution)" field.
- Licence: the item's "Terms of use" field (licenseInfo), which Hub shows as the licence. It is set separately, so it can wait for Legal without editing descriptions twice.

Licence by source (Legal agreed in a meeting before 19 Dec 2026: CC BY 4.0 for the City's own spatial data; other owners' data uses the owner's terms):
- City planning data (City Transformation and Spatial Planning): CC BY 4.0, credit "City of Johannesburg".
- CGIS base data (cadastre, zoning, property): keep the CGIS GeoLIS terms and credit.
- Third-party data (Gauteng, Stats SA, GCRO and others): the source's own terms and credit.

Prompt to paste:

> Job 11: data date, custodian, update frequency and licence. Same method: backup, dry run, trial, then the rest, with an undo, and wait for my go at each step.
>
> **Part A: description line and credits.**
> 1. Read-only. For each public isdp_publisher item (layers, map and scene services, PDFs, maps and apps, not the CSV and shapefile download copies), collect:
>    - **Data date evidence:** a year or date in the title or description; for layers, the newest date in the data's own date fields, if any; for PDFs, the document's creation date; the item's created date. Mark a plan's end year (like 2040) as not a data date.
>    - **Custodian:** the department that produced it, from tags, folder, title, description or current credits. Use the City department name, or the outside source (Gauteng, Stats SA, GCRO, CGIS) for third-party data.
>    - **Update frequency:** "once-off" for plans, frameworks, policies and reports; "as needed" for living City layers; "yearly" only where the description says so.
>    - **Source group for the licence:** City planning, CGIS, or third party (name it).
>    - The current description start, credits and terms of use.
>
>    Put it in a spreadsheet with a proposed value and a confidence (high, medium, low) for each fact. Don't guess: leave it blank if there's no evidence.
> 2. Proposed first line for descriptions:
>    "Data date: <Month YYYY or YYYY>. Custodian: <department or source>. Updated: <once-off / as needed / yearly>."
>    Proposed credits: "City of Johannesburg, <department>" or the outside source's own credit.
> 3. Dry run: show the new line and credits for every item where date and custodian are high or medium. Download copies get the same values as their parent layer. Low and blank go on a separate list, grouped by department, for me to send to the teams.
> 4. Trial on 5 items, then check signed out that their Data Hub pages show the line and the credit.
> 5. The rest in batches of 50, stopping at the first error.
>
> **Part B: licence. Legal has agreed: CC BY 4.0 for the City's own spatial data; every other owner's data uses that owner's terms.**
> 6. Dry run: show, by source group, how many items would get each licence text in "Terms of use". City data: "CC BY 4.0. Credit: City of Johannesburg." with a link to the licence. CGIS: the CGIS GeoLIS terms. Third party: the owner's own terms and credit. List any third-party item whose owner's terms we don't have, and leave those unchanged.
> 7. Trial on 5, then the rest in batches of 50, after my go.
>
> Keep the rest of each description exactly as it is. Change nothing until I say go at each step.
