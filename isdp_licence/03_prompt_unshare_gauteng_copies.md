# Job 3: replace the Gauteng copies with Gauteng's live layers

Copy everything below the line into Claude Code, in the isdp_licence folder.

---

The ISDP portal (isdp.joburg.org.za/portal) publishes its own copies of five Gauteng Provincial Government layers, downloaded from the Gauteng GIS portal on 7 and 8 December 2026. Gauteng's terms of use forbid copying their data to make a separate service and redistributing it. They do allow a public, non-commercial site to show Gauteng's own live services, with their credit. So:

- Part A: make the five ISDP copies private to the organisation (staff keep them for internal use).
- Part B: add Gauteng's five live services to ISDP as public, view-only items, so the public still sees the layers.

## The five layers

| ISDP copy (item ID) | Title of the copy | Gauteng live service | Gauteng item ID |
|---|---|---|---|
| e41a88cd07004fa1a799cfd175e205fc | Gauteng Rivers 1:50 000 (2022) | https://gisportal.gauteng.gov.za/server/rest/services/Hosted/River_50000_Gauteng_2022/FeatureServer | 64e290feb71145709b745c602bfa91aa |
| 4fd29dea30d7441cb24b557ca6bfc4d7 | Gauteng River Buffers (2022) | https://gisportal.gauteng.gov.za/server/rest/services/Hosted/Gauteng_River_50000_buffer2022/FeatureServer | ecf3146b37fe4b21b63bed6ab618f954 |
| eccd56be4d0d4a7899546cc7865c2c81 | Gauteng Wetlands (2024) | https://gisportal.gauteng.gov.za/server/rest/services/Hosted/Gauteng_Wetlands_2024/FeatureServer | e5ed06e684704370bff755013015c22b |
| b7e5c7c461c9452f89b78166c6f9c97e | Gauteng Wetland Buffers (2025) | https://gisportal.gauteng.gov.za/server/rest/services/Hosted/Gauteng_Wetland_Buffers2025/FeatureServer | 4539075995e3461d975058ff7f29864b |
| 045f8d46d2b14ffdbef9471f164ba585 | Gauteng EMF Environmental Management Zones (2021) | https://gisportal.gauteng.gov.za/server/rest/services/Hosted/GPEMF_Environmental_Management_zones/FeatureServer | 3eecdaa4b89c4ee6943af8140f4863cb |

The Gauteng item page for each is https://gisportal.gauteng.gov.za/portal/home/item.html?id=<Gauteng item ID>.

## Part A: the ISDP copies

- Stop sharing each copy with Everyone (public). Keep it shared with the organisation and any groups it is in now. Do not delete anything and do not change the data. Editing was already switched off in job 1.
- Find any download copy items made from these five (CSV, shapefile, file geodatabase, GeoJSON) and treat them the same way.
- Change the copies' Terms of use to: "Gauteng Provincial Government data, copied from the Gauteng GIS portal for City internal use only. Not for redistribution. Maps © Office of the Premier; Data © Gauteng Department of Environment."
- List every public web map, app, story map or Data Hub page that uses a copy. For each one, plan to swap the copy for the matching live Gauteng item from Part B, so the map keeps the layer for the public.

## Part B: the live Gauteng items

For each of the five, add a new item to ISDP that points to Gauteng's live service (an item of type Feature Service whose URL is the Gauteng service address; no data is copied). Owner: the same account as the copy. Then set:

- Title: the same title as the copy, followed by " (live from Gauteng GIS portal)".
- Summary: one sentence on what the layer shows, ending "Shown live from the Gauteng GIS portal."
- Description: what the layer shows; "Data owner: Gauteng Department of Environment"; "Shown live from the Gauteng GIS portal; the data stays on Gauteng's server and updates when Gauteng updates it"; "Update frequency: When the province updates it"; and a link to the Gauteng item page.
- Credits: "Maps © Office of the Premier; Data © Gauteng Department of Environment"
- Terms of use: "Gauteng Provincial Government data, shown live from the Gauteng GIS portal under the Gauteng Office of the Premier's terms of use. View only: not for copying, downloading or redistribution. Full terms: <link to the Gauteng item page>."
- Tags and categories: copy them from the ISDP copy (topic: Environment).
- Thumbnail: copy it from the ISDP copy.
- Share with Everyone (public).

## Rules

- Use the ArcGIS API for Python with ArcGIS Pro's sign-in (GIS("pro")), as in job 1. Never save or print a password.
- First save a backup CSV of each copy's sharing (everyone, org, groups) and Terms of use, and of every map you will change, and write a short undo script that reverses Parts A and B (re-share the copies, restore the text and maps, remove the new items).
- Before adding anything, check without signing in that each Gauteng service still answers and allows Query only. If one doesn't, skip it and tell me.
- Step 1: dry run. List the five copies with their sharing now and after, the five new items you will add, and every public map, app or page that uses a copy and how you will swap it. Change nothing.
- Step 2: only after I say go, do Part B first (add the live items, share them), then swap them into any public maps, then Part A (unshare the copies).
- Step 3: check without signing in: each copy's item page now asks for a sign-in; each new live item opens, shows its features on the map, and has no download option on the Data Hub. If the Data Hub offers a download for a live item, tell me. Then give me a summary and where the backup is.
