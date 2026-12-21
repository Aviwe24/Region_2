# Job 12 step 4: hide the 12 old rail items

Paste into the PC session only after Aviwe's Near Me test passes (both "Closest railway station" and "Closest Gautrain station").

Signed-out baseline (cloud session, 21 Dec 2026): all 12 public; public total 1,901 (search `orgid:0123456789ABCDEF`); isdp_publisher 1,360.
Signed-out check of the Gauteng Railroad service from the city centre (3 km): PRASA stations return 8 (Johannesburg, Braamfontein, Park area stations); Gautrain stations return Park.

Prompt to paste:

> Job 12 step 4: hide the 12 old rail items. My Near Me test passed. Same method: backup, dry run, trial, then the rest, with an undo, and wait for my go at each step.
>
> **Items** (should match `job12\planned\rail_ids.json`; if not, stop and tell me):
> - Railway Stations 423c9f4414374e5a9552fc839ebf7243, Railway Lines 9bda391f78724c818884e92aae3739dd, Gautrain Rail 4f95ea43bd1f484c94c8652b0f5e57ae, Gautrain Station 684af693acdf44c4b0166f91fb4d636a.
> - Copies: 06289d8aba1641d99eab9573d71a14b2, 81fa7831f4cd4f8a9afdaf503fd47f78, fb385a48999a4425900424f6e295508a, a0996b8e8d484368b4fb234ebfa38344, 755a661cf71942f6b743c819a9c699c4, 801e082ab73b41458faf4ec5b1097274, d36779905474404a907727390e0e8793, 3e9eb81cfedb47c2a5f555679d6137b6.
>
> **Rules.**
> - Hide = organization only (everyone off, org on). Owner, groups, terms, description, title and folder stay. Delete nothing.
> - Use `hide_items.py` with a new `rail` mode. It must write its own backup (`hide_backup_rail.json`) and must not touch `hide_backup.json`. The undo log line says `rail`. Undo: `hide_items.py undo rail`.
> - Don't touch the rail layers inside plans (SDF 2040, Mining Belt West, Lanseria, Zandspruit, Grand Central), the new item 9c01e907b45c4a2a813fd60f8fbc09c0, or the SPMS Viewer web map and app.
> - Don't run `job7\undo_viewer.py`.
>
> **Steps.**
> 1. Back up and dry run: list the 12 with title, type, current sharing and groups. Rerun `usage_check.py rail` signed out; it should find nothing that still uses them. Wait for my go.
> 2. Trial on 2: Gautrain Station 684af693 and its CSV copy 06289d8a. Check signed out that both no longer open. Wait for my go.
> 3. The other 10. Check signed out that all 12 no longer open and the SPMS Viewer still draws the Gauteng stations and CGIS lines.
> 4. Report: counts, any failure, undo command. Keep it short.
