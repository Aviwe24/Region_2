# Job 16: quick batch (F2 broken Hub pages, C3 duplicates and old versions)

Cloud signed-out check, 21 Dec 2026, before writing this:
- C2, the 97 esri_apps items, is dropped. They are Esri's built-in app, licence and SDK records (Survey123, Field Maps, Experience Builder, StoryMaps, App Bundles, User License Type Extensions). Hiding them risks breaking public forms, apps and story maps, which goes against the access goal. None are in Data Hub search. Count public City items without them instead.
- Retail (copy 2) 73198a66 points to the same service as Retail c9a99bb4 (Hosted/Retail, 521 features). Retail is in the catalog; the copy is a 76-byte item with no description. A true duplicate.
- Knowledge Precinct: c6ceb5aa ("HIA CMP", Published May 2016) and ed5d86fd ("HIA and CMP", Published September 2016, in the catalog) are two different PDFs (28.8 MB and 29.0 MB). Probably a draft and a final, not a duplicate.
- "SDF" d55f9774 is the old SDF 2016 feature service. It's a superseded plan, not a duplicate.

Prompt to paste:

> Job 16: quick batch. Same method: backup, dry run, trial, then the rest, with an undo, and wait for my go at each step. Read-only until I say go.
>
> **Part 1: the 2 Data Hub layers that show "This page may have been moved or deleted"** (your job10b\todo.md). For each: find why (a multi-layer service linked with /datasets/ instead of /maps/, a missing catalog share, or something else) and propose the smallest fix. Show me the fix before making it.
>
> **Part 2: duplicates and old versions.** Dry run only:
> - Retail (copy 2) 73198a66: same service as Retail c9a99bb4. Confirm which item owns the hosted service. Proposed: hide the copy (org-only, new `dupes` mode in hide_items.py with its own dated backup). After hiding, check signed out that the Retail service still answers.
> - Knowledge Precinct HIA CMP c6ceb5aa (May 2016) and Knowledge Precinct HIA and CMP ed5d86fd (Sept 2016): compare the cover and first pages. Tell me if one is a draft and the other the final, or if they're the same document.
> - SDF d55f9774 (old SDF 2016): tell me what it holds, whether anything public uses it, and its current title and description.
>
> Superseded plans and drafts stay public and get a label, not hidden. Propose the new title for each, e.g. "SDF 2016 (superseded by SDF 2040)" or "... (draft, May 2016)", and a first description line saying what replaced it, with a link to the current version. Show me in the dry run; don't change titles yet.
>
> Don't touch any esri_apps or esri_webstyles items.
>
> Send me one short report with a dry run spreadsheet, then wait.
