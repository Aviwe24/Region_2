# Job 3: stop sharing the Gauteng copies with the public

Copy everything below the line into Claude Code, in the isdp_licence folder.

---

The ISDP portal (isdp.joburg.org.za/portal) publishes its own copies of five Gauteng Provincial Government layers, downloaded from the Gauteng GIS portal on 7 and 8 December 2026. Gauteng's terms of use forbid copying their data to make a separate service and redistributing it to third parties. Make these five copies private to the organisation.

The five items (all hosted feature layers owned by 10114654@JOBURG; editing was already switched off in job 1):

| ISDP item ID | Title |
|---|---|
| e41a88cd07004fa1a799cfd175e205fc | Gauteng Rivers 1:50 000 (2022) |
| 4fd29dea30d7441cb24b557ca6bfc4d7 | Gauteng River Buffers (2022) |
| eccd56be4d0d4a7899546cc7865c2c81 | Gauteng Wetlands (2024) |
| b7e5c7c461c9452f89b78166c6f9c97e | Gauteng Wetland Buffers (2025) |
| 045f8d46d2b14ffdbef9471f164ba585 | Gauteng EMF Environmental Management Zones (2021) |

What to change:
- Stop sharing each item with Everyone (public). Keep it shared with the organisation and with any groups it is in now. Do not delete anything and do not change the data.
- Also find any download copy items made from these five (CSV, shapefile, file geodatabase, GeoJSON) and treat them the same way.
- Change the Terms of use text on the five items to: "Gauteng Provincial Government data, copied from the Gauteng GIS portal for City internal use only. Not for redistribution. Maps © Office of the Premier; Data © Gauteng Department of Environment." Save the old text in the backup.

Rules:
- Use the ArcGIS API for Python with ArcGIS Pro's sign-in (GIS("pro")), as in job 1. Never save or print a password.
- First save a backup CSV of each item's current sharing (everyone, org, groups) and Terms of use text, and write a short undo script.
- List every public web map, app, story map or Data Hub page that uses any of these items. If any public item uses one, stop and tell me before changing it, because that map would lose the layer for the public.
- Step 1: dry run. List each item, its sharing now, what it will become, and anything that uses it. Change nothing.
- Step 2: only after I say go, change all five (and their download copies), then check without signing in that each item page and service now asks for a sign-in, and give me a summary and where the backup is.

Later, separate step (do not do now): add Gauteng's own live services to ISDP in place of the copies, which Gauteng's terms allow for a public non-commercial site, with the credit "Maps © Office of the Premier; Data © Gauteng Department of Environment":
- https://gisportal.gauteng.gov.za/server/rest/services/Hosted/River_50000_Gauteng_2022/FeatureServer
- https://gisportal.gauteng.gov.za/server/rest/services/Hosted/Gauteng_River_50000_buffer2022/FeatureServer
- https://gisportal.gauteng.gov.za/server/rest/services/Hosted/Gauteng_Wetlands_2024/FeatureServer
- https://gisportal.gauteng.gov.za/server/rest/services/Hosted/Gauteng_Wetland_Buffers2025/FeatureServer
- https://gisportal.gauteng.gov.za/server/rest/services/Hosted/GPEMF_Environmental_Management_zones/FeatureServer
