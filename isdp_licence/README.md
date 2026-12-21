# ISDP licence and downloads work

Folder for the Claude Code jobs on the ISDP portal (isdp.joburg.org.za/portal).
Prepared 16 December 2026.

## Set up (once)

1. On your PC, create the folder `%USERPROFILE%\LocalWork\isdp_licence`.
2. Put every file from this folder into it.
3. Open Claude Code (or Claude Desktop with Claude Code) in that folder.

## Files

| File | What it is |
|---|---|
| `01_prompt_turn_off_public_editing.md` | Job 1: turn off public editing on 26 layers. Run this first. |
| `public_editable_layers_2026-12-16.csv` | The 26 public layers that anyone can edit or delete, checked 16 December 2026. Used by job 1. |
| `02_prompt_turn_off_cgis_downloads.md` | Job 2: turn off downloads on CGIS items. Run after job 1. |
| `ISDP_licence_groups_2026-12-16.xlsx` | Every public item sorted into the four licence groups. Used by job 2. |

## Order

1. Job 1: turn off public editing (urgent).
2. Check the Gauteng GIS portal terms for the hosted Gauteng layers (rivers, wetlands, EMF zones).
3. Job 2: turn off downloads on CGIS items.

Each job does a dry run first, then 10 items, then waits for you before doing the rest, and keeps a backup so it can be undone.
Never type your password into the chat; the script asks for it when it runs.

## Job 5: clean-up (done 16 Dec 2026)
68 items changed from public to organisation only: 64 placeholder images, 3 form templates and SampleWorldCities. Nothing was deleted.
Checked signed out from the cloud session: 68 of 68 are closed to the public.
The 9 form layers were left public. They are live Survey123 forms that only accept new submissions, and none has had a submission since August 2025. Ask their owners whether each consultation is still open.
Backup and undo.py are in LocalWork\isdp_licence\job5 on the PC.

## Job 6: clean-up part 2 (done 17 Dec 2026)
- 86 items changed to organisation only: 50 images, 28 archived items, 7 duplicates and the Hexagon Soweto test layer.
- The old SPMS Viewer map (e48af527…) was hidden too, although the plan was to hold it back. It is not linked from anything public. To put it back, run undo.py with its ID.

## Job 7 (17 Dec 2026, partly done)
- 7 titles cleaned: 2 floodlines and 5 Gauteng live layers. Credits are intact.
- 5 CGIS download copies are hidden. The Data Hub page still links to them, so those links need new wording.
- The SPMS Viewer pop-up now gets township names from the CGIS Property service (layers 15 and 16), which is public. Townships (download copy) is unused and can be hidden.
- Not done yet: the other 204 renames, 12 publishing files and 192 Esri sample packages.
- The pop-up's "Applications nearby" part reads 64b95547…, which is not public. Check what the public sees there.

## Job 8 (done 17 Dec 2026)
- Data Hub page wording changed. No links to hidden download copies remain.
- 205 items hidden: Townships (download copy), 12 service definitions and 192 esri_nav packages.
- 249 titles cleaned.
- Checked signed out from the cloud session:
  - 1,905 public items now.
  - 0 service definitions, 0 esri_nav items and 0 download copies are public.
  - Only 2 messy titles are left, both forms.
- Left for later:
  - Retail (copy 2)
  - 97 esri_apps items, such as "ArcGIS Earth" and app templates. Leave the 16 esri_webstyles items public, because maps use them.

## Job 9A (done 17 Dec 2026)
- 6 links now point to live CGIS layers: Registered Stands, Proclaimed Townships and Registered Farm Portions.
- Property and Zoning are now in Data Hub search, with no download. Their map extents are set to Johannesburg.
- 4 hosted cadastre copies hidden: Erven, Township, Parent Farms and Farm Portions.
- Checked signed out from the cloud session.

## Job 9B (done 17 Dec 2026)
- 14 topics and 7 subtopics created. 1,290 items now carry a topic, with no failures.
- The new "Browse by topic" section on the Data Hub page has the Dataset filter dropped, so documents show too.
- Gap found from the cloud session: only 302 of the 1,290 items are in the Data Hub catalog group (ISDP Data Site Content), so the rest can't be found in Data Hub search. Of the 988 left out:
  - 728 are CSV or shapefile download copies. Leave them out; they belong on their layer's page.
  - About 260 are PDFs, layers and other files. Add them to the group (job 9C).

## Job 9C (done 17 Dec 2026)
- 232 items added to Data Hub search. 23 left out. 5 title typos fixed.
- Held for a decision: Innercity Bad Buildings (its service needs a login), Disaster Management Incidents (street locations), the old SDF 2016, and Knowledge Precinct HIA CMP.
- The portal manager decided to keep the Valuation Purchases items public, as they are. They are the map service, the web map, Full Title Purchases and Sectional Title Purchases. They show buyers' and sellers' names from CGIS's ValuationPurchases service.

## Job 10A (done 17 Dec 2026)
- 1,194 new pictures: 1,147 drawn from the data or document, and 47 plain teal title cards.
- 19 items left with no picture on purpose: 17 Survey123 form layers, and Wetland Audit Part 1 and 2.
- Side effect: "Date updated" now shows 17 Dec 2026 on these items, so item descriptions should state the real data date.

## Job 10C (done 18 Dec 2026)
- All of Fatima Coovadia's content (T1-66020500@JOBURG, a consultant who has left) moved to 10114654: 947 items, 3 Hub sites with 89 pages, and 8 groups. Folders, groups and sharing match the backup, and every view stayed with its main layer.
- What worked: views can't move alone but follow their main layer, so items moved in 56 units, each survey or workflow whole. "Transfer all" failed partway on a view (500 error), and shared-update groups need the "confirm item control" flag to share back.
- Her root items are in the folder "From Fatima Coovadia". 3 items were deleted, all broken: 2 records and the orphan view 95759647.
- Fatima is now Viewer/Viewer (was Administrator/Creator), out of TRAINING-SITE Core Team, and her account is still active. Creator seats: 4 of 5 used.
- Checked signed out from the cloud session: 1,905 public items, and Fatima owns 0 public items.
- Still open: her 61 empty folders, and the Stakeholder Registration and Comment Form, which can't take public submissions (a fault from before this job).

## Job 10B (main move done 18 Dec 2026)
- New built-in account isdp_publisher ("City of Johannesburg | ISDP", public profile, Creator, Publisher role) now owns 1,356 public items: layers, services, documents, maps and apps. Dataset pages show the City, not "Private Member".
- Group "ISDP Publishers" (shared update) lets portaladmin, Joshua and Matimba keep editing. isdp_publisher is not in the Workflow Manager Admin groups.
- portaladmin's public name is now "ISDP Portal Administrator".
- Kept with 10114654 on purpose: forms, Survey123 layers, the 2 Stakeholder layers and 3 survey web maps, Hub sites and pages, and site images.
- Checked signed out from the cloud session: 1,905 public items; owners: isdp_publisher 1,356, 10114654 393, esri_apps 97, portaladmin 36, esri_webstyles 16, Joshua 4, Matimba 3. 15 public forms, none newly published.
- Next: Joshua's 4 items and Matimba's 2 Mining Belt West items. Open: a square crest logo, and the Kew-Wynberg draft report.
- Follow-up, 18 Dec: Joshua's 4 and Matimba's 2 Mining Belt West items moved to isdp_publisher. Matimba's Kew-Wynberg draft report hidden, after removing its links from the 2 public Spatial Planning pages. The 3 survey web maps stay with 10114654.
- Checked signed out: 1,904 public items; isdp_publisher 1,362, 10114654 393, esri_apps 97, portaladmin 36, esri_webstyles 16. No staff account other than 10114654 owns public items.
- To do: publish Matimba's final report through isdp_publisher and relink both pages; fix 2 Data-Hub-only layers that show "moved or deleted".
- Later, 18 Dec: 5 items added to Data Hub search (SDF 2040 Spatial Framework layer, 3 web scenes, Tourism Routes Viewer). Disaster Management Incidents and Valuation Purchases left out on purpose. Kliptown UDF main layer moved to isdp_publisher, and its public view followed.
- Final check, signed out: all 559 items in Data Hub search are owned by isdp_publisher. 10114654 keeps 392 public items, all images, Hub pages, sites and Survey123 forms with their layers and web maps. "Private Member" is gone from every dataset page.

## Job 11 Part A (done 19 Dec 2026)
- 1,131 public items now start with one line: "Data date: ..." (data, maps, apps) or "Published: ..." (documents), then "Custodian: ..." and "Updated: ...". The rest of each description is unchanged. 55 live CGIS layers read "Data date: live ... maintained by CGIS". Download copies carry their layer's line.
- 216 items are on the teams list (no real date or no custodian) and keep their description as it was. 16 left out (Valuation Purchases, Disaster Management Incidents, print layouts and tools).
- Checked signed out from the cloud session: 1,131 of isdp_publisher's 1,363 public items start with the line. Public total 1,906: 2 new Census 2022 download copies (CSV and shapefile) were published from 10114654 on 19 Dec, outside this job.
- Notes for later: rename "Housing Strategy" to its real title "Johannesburg Inner City Housing Strategy & Implementation Plan 2014-2021"; TOD Standard is ITDP's, not City data.
- Next: Part B, the terms of use (licence).

## Job 11 Part B: terms of use (done 19 Dec)
- Trial of 7 items, then 7 batches: 1,233 items have new terms of use; 0 skipped, 0 failed. Only the terms field changed.
- My signed-out check: all 1,365 isdp_publisher items still public. None of the 1,233 updated items keeps the old "may not be redistributed to third parties" text. 132 unchanged as planned (110 still carry the old City text).
- Unchanged and waiting: 33 owner to confirm (Air Pollution: EISD; BRT and the BRT Stations and Artists PDF: Transportation; EMS Fire Stations and Be Safe Centres: Disaster Management); 12 rail items (replaced by live CGIS lines and Gauteng stations, then hidden); 4 to hide (3 orphan download copies, Risk Assessments); 59 kept as now (Southern Farms, consultant group e, unreadable documents); 16 left out; 8 outside sources.
- Undo: the PC session's terms_undo_log.csv and undo_terms.py (job11\partb).
- Hub shows only a CC BY or ODbL badge for those items, not the credit line. A "How to cite" line could be a later job.
- Hidden 19 Dec (org-only, nothing deleted; undo in job11\partb\hide): Risk Assessments, Health Facilities CSV and shapefile copies, Soweto Illustrator copy, Proposed Voting Districts 2026, Innercity Bad Buildings. The last two and Risk Assessments pointed to an internal City service that needs a login. Public isdp_publisher items now 1,359.

## Job 12: rail, one source (steps 1-3 done 19-21 Dec; step 4 waiting)
- SPMS Viewer Web Map (37e128e4): rail lines now come live from the CGIS Transportation service (PRASA Railway Lines, Gautrain Railway Lines); stations come live from the Gauteng GDRT "Railroad (2026)" service (PRASA and Gautrain stations, view only). The 4 old rail layers and the OSM Railway Stations layer were removed. The app's 8 Near Me references point to the Gauteng station layers.
- Round 1 was undone (PRASA line popup had no fields); round 2 added one hidden OBJECTID field and passed.
- New Data Hub item "Gauteng Rail Network and Stations (2026)" (9c01e907b45c4a2a813fd60f8fbc09c0), public, isdp_publisher, no download, Gauteng view-only terms. Shared with "ISDP Data Site Content" (b7b51892, org-only catalog group) and "Data Hub" (b9157ba7).
- Checked signed out: 0 old rail layers in the web map, 2 Gauteng layers; app has 8 Gauteng references; new item public, correct credits and terms, catalog search total 1.
- Lesson: the catalog group is org-only, so a signed-out group list never shows it. Every new public item must be shared with b7b51892 (add to the publishing standard).
- Step 4, waiting on the user's own Near Me test: hide 12 rail items (org-only, undo log, trial of 2 then 10): 423c9f44, 9bda391f, 4f95ea43, 684af693 and copies 06289d8a, 81fa7831, fb385a48, a0996b8e, 755a661c, 801e082a, d3677990, 3e9eb81c.
- Step 4 prompt ready: `12_prompt_rail_hide.md`. Signed-out baseline 21 Dec: all 12 public; public total 1,901; isdp_publisher 1,360. Expected after: 1,889 and 1,348.
- Step 4 trial done 21 Dec: Gautrain Station 684af693 and its CSV 06289d8a hidden. Backup hide_backup_rail_20261221_071818.json; undo `hide_items.py undo rail <id>`. Checked signed out: both 403, 10 still public, total 1,899, isdp_publisher 1,358, new item still in the catalog.
- Step 4 done 21 Dec: the other 10 hidden (backup hide_backup_rail_20261221_080620.json; undo `hide_items.py undo rail <id>`). Checked signed out: all 12 return 403 and are out of search; public total 1,889; isdp_publisher 1,348; SPMS Viewer web map has no old rail IDs and 2 Gauteng Railroad layers; new item still in the catalog. The Transport group is off when the viewer opens (as before). Job 12 complete.

## Job 15: public Survey123 forms (dry run 21 Dec 2026, no changes yet)
- PC dry run: 15 public forms, 20 public Survey123 services. Cloud signed-out check agrees: no public service returns records to a signed-out user.
- Risk: 2 public parent services (Stakeholder Comment Form 4ef1fd30, Stakeholder Registration and Comment Form fd2f6034) allow anonymous query. Empty now, but comments sent through the live form would be readable (names, age, race, contact details). Plan: hide both (action 1), and 3 orphan template views that accept submissions (action 2).
- The 10 Local Plans / SDF / SPFP workflow views allow public Create, Query and Update, but ownership-based access blocks anonymous query, update and delete. Safe as they are; ask the teams later.
- Broken Stakeholder Registration and Comment Form: view has no Create. Recommended: retire (org-only); no public page links it.
- Trial done 21 Dec 12:27: parents 4ef1fd30 and fd2f6034 hidden (backup hide_backup_forms_20261221_122739.json; undo `hide_items.py undo forms <id>`). Cloud signed-out check: both items 403, the parent service itself refuses queries (499 token required), live view 403bf9af public with Create, public total 1,887. Template 3 view 199dce2d held: 2 Local Plans workflow forms link to its form e244b68c (hidden in job 5).
- Templates 1 and 2 hidden 21 Dec 12:52 (450e7e8f, 590c90dd; backup hide_backup_forms_20261221_125245.json). Cloud signed-out check: both 403, services refuse anonymous access, public total 1,885. Held: Template 3, broken Stakeholder Registration and Comment Form, 10 workflow forms, Housing form.

## Job 16: quick batch (21 Dec 2026)
- C2 dropped: the 97 esri_apps items are Esri system records; leave them.
- Disaster Management Incidents 7eabe425 added to the catalog; its Data Hub page opens (547 records). Note: 55 records give a house-number address with injury or death counts.
- Retail: all 10 tourism maps repointed from the copy 73198a66 to Retail c9a99bb4; copy hidden (`dupes` mode). Cloud check: copy 403, Retail service 521 features, public total 1,884.
- Labels: "SDF 2016 (superseded by SDF 2040)" d55f9774 and "Knowledge Precinct HIA and CMP (earlier issue, May 2016)" c6ceb5aa, each with a first line linking to the current version; both added to the catalog. SDF "Data date: March 2005" (written by job 11) to confirm with Spatial Planning.
- A Data Hub page opens only if the item is in the catalog group b7b51892.
- Open: the 10 tourism maps use the private layer "resturante_2" 685a1840, so the Tourism Routes Viewer asks visitors to sign in. Same service as the public Restaurants ae7a09a9 (in the catalog; AfriGIS "view only" terms, still an open decision).
- Restaurants done 21 Dec 17:43: Restaurants ae7a09a9 given the pop-up ("Restaurant: {name}") and symbol; all 10 tourism maps repointed from the private 685a1840. Cloud check: no public web map uses 685a1840, 11 use ae7a09a9, total 1,884. The Tourism Routes Viewer no longer asks for sign-in. 685a1840 left as is (private, unused publicly). Job 16 done.
