# ISDP open-data work: handover for a new session (21 Dec 2026)

## What this is
The user runs the City of Johannesburg ISDP portal (https://isdp.joburg.org.za, ArcGIS Enterprise 11.5; Hub site https://isdp.joburg.org.za/portal/apps/sites/#/isdp-data-site; SPMS Map Viewer https://isdp.joburg.org.za/portal/apps/experiencebuilder/experience/?id=f109d26371694b559efc427526530101).
Goal: bring ISDP up to the best open-data portals (DC, London, Toronto, Singapore). Priorities: clean-up, ownership, findable, trustworthy (date, owner, update frequency, licence), rules and quarterly review, world class.

## How the work is split
- A Claude Code session on the user's PC (ArcGIS Pro, GIS("pro")) makes all portal changes.
- The cloud session (this repo) writes analysis and self-contained paste prompts, and runs signed-out, read-only REST checks. It makes no portal changes.
- The PC session can't read this repo: every prompt must stand alone. Don't tell it about internal sources (e.g. the inventory); use them only to make the instructions better.

## Style
Plain, short answers. The user often asks to "red team" or "simplify" a prompt.

## Rules (keep)
- Never ask for or paste passwords. Scripts sign in with GIS("pro") or a browser.
- Every job: backup, dry run, small trial, then the rest, with an undo, waiting for the user's go at each step.
- Treat the user's email as private. Don't publish the CGIS Metadata Policy or Security Guidelines or copy server names from them. Don't store the Spatial Data Inventory 2024 PDF or copy staff contacts.
- Internal notes ("confirm with ...") go in a review column only, never in public fields.
- Dataset links need /portal/apps/sites/...; without /portal they 404.
- Catalog check (signed out): portal/sharing/rest/search?f=json&q=id:<id>&filter=group:b7b51892bd154459b10a97d8ff475a37. That group is org-only, so it never appears in a signed-out group list.

## Decisions made by the user
- Licence: CC BY 4.0 for the City's own spatial data (Legal agreed); other owners' data keeps the owner's terms.
- Consultant work the City paid for: CC BY, "Prepared by <consultant> for the City of Johannesburg". Developer-paid plans: "© <developer>", reuse needs their permission.
- Keep Valuation Purchases public. Glenadrienne stays public. Old SPMS Viewer hidden. Don't disable Fatima's account; Matimba keeps Creator. Housing Strategy custodian: Department of Human Settlements.
- Rail: lines from CGIS live, stations from the Gauteng portal live (stations outside Johannesburg are fine); OSM stations removed; old rail items to be hidden.

- Goal: make City data as accessible as possible. Data the 2024 inventory marks City-only (C) or internal (I) stays public as it is; the user handles owner confirmation. Don't propose hiding it or holding it back for confirmation (21 Dec).
- Superseded plans and drafts stay public with a label ("(superseded by ...)", "(draft, <date>)") and a link to the current version, not hidden. Only true duplicates are hidden. Don't hide the esri_apps or esri_webstyles items (21 Dec).

## Where things stand
Full job log: isdp_licence/README.md (jobs 1-12). Job 11 notes and findings: isdp_licence/11_prompt_data_dates.md.

## Next steps
1. Job 12 is done (21 Dec): all 12 old rail items hidden and checked signed out (public total 1,889). Optional: switch the Transport group on by default in the SPMS Viewer.
2. Owner confirmation: the user handles it (21 Dec). The 33 items with old terms (Air Pollution, BRT, EMS Fire Stations, Be Safe Centres) stay public as they are until the user says otherwise. Illegal Dumping (Pikitup, internal in the inventory) stays public with CC BY.
3. Legal: the user is sending drafts/Legal_entities_consultants.txt (entities, consultants, developers).
4. Southern Farms: ask JPC who paid.
5. Later: "How to cite" line (Hub shows only the licence badge); JRA Stormwater missing its Part A line; Restaurants (AfriGIS), Property Viewer Layer and Disaster Management Incidents decisions; rename Housing Strategy; teams list to departments; square crest logo; Fatima's 61 empty folders; old categories; Stakeholder form fix; quarterly review; publishing standard (new public items owned by isdp_publisher and shared with b7b51892); Gauteng permission letter; CGIS email; Matimba's Kew-Wynberg final report; rotate the AD service account password.

## PC session handover (21 Dec)
The PC session wrote C:\Users\aviwe\LocalWork\isdp_licence\HANDOVER_PC.md (job folders, undo commands, reusable scripts). Watch for:
- hide_items.py would overwrite its first backup if given a new mode: the rail run needs its own backup file.
- Don't run job7\undo_viewer.py: it restores a 17 Dec web map and would wipe Job 12. Use job12\undo_items.py.
- Helper kexec.py now lives in isdp_licence\tools on the PC.
