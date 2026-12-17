# Job 10: real pictures (thumbnails) for datasets

The situation on 17 Dec 2026, counting the City's public data items:
- 1,083 have no picture, so the Data Hub shows a grey icon.
- 106 have a plain coloured card with a topic name, such as "Urban Planning" or "Climate Change".

## Prompt to paste

> Job 10: thumbnails. No files from me. Same method as before: back up first, a dry run, a trial, then the rest, waiting for my go at each step, with an undo.py.
>
> **Goal.** Every public City data item gets a real picture, 600 × 400 PNG, showing its own data.
>
> **Which items.** Public items owned by @JOBURG accounts or portaladmin, of these types: Feature Service, Map Service, Scene Service, Web Map, CSV, Shapefile, PDF.
> Do them in this order:
> 1. Items with no thumbnail.
> 2. Items with a generic card: thumbnail file named Urban_Planning.png, Climate_Change.png, Infrastructure.png, Transportation.png, Economic_Development.png, or ago_downloaded.*.
> 3. Don't touch items that already have their own picture. The Erven card photo is an example.
>
> **How to make each picture**
> - **Feature Service and Map Service:** use the portal's print service (Utilities/PrintingTools, Export Web Map, format PNG32, 600 × 400) with a light basemap and the layer drawn in its own symbols, zoomed to the layer's extent. If the layer only draws when zoomed in (a minScale), zoom to a sample area in the City centre at that scale.
> - **Web Map:** the same, using the web map itself.
> - **Scene Service:** a 2D print of the layer's footprint is fine.
> - **CSV and Shapefile download copies:** use the same picture as the layer they were made from. The title starts with the layer name.
> - **PDF:** an image of page 1, cropped to 600 × 400 from the top.
> - Add a small strip along the bottom with the item title in white on City teal (#005470), so cards are easy to tell apart.
>
> **Steps**
> 1. Back up every target item's current thumbnail to job10\backup.
> 2. Dry run: list the items by group and type with counts. Make 10 sample pictures in job10\samples (2 map services, 2 feature services, 2 web maps, 2 PDFs, 2 downloads) and show them to me. Change nothing on the portal.
> 3. After my go, apply to the 10 samples and check them signed out on the Data Hub.
> 4. After my go, do the rest in batches of 50 and log failures. Then give me a short summary to paste to my other Claude session: counts by type, any failures, and any items left with no picture.

---

## Part B: fix "Private Member" on dataset pages

Public items by owner, 17 Dec 2026:

| Owner | Public items | What the public sees |
|---|---|---|
| 10114654@JOBURG | 1,222 | "Private Member" (profile is private) |
| T1-66020500@JOBURG | 490 | a staff member's full name |
| portaladmin | 73 | "portaladmin" plus a staff member's name |
| 10118134, 10114438 | 7 | "Private Member" |

Leading city portals show the department, not a person. The fix is one publisher account:
- **Name:** "City of Johannesburg | ISDP"
- **Profile:** public, with the Joburg logo
- **Owns:** all public City items

The staff who edit them keep their rights through a shared group.

> Job 10B: owner shown on dataset pages. No files from me. Same method: back up, a dry run, a trial, then the rest, waiting for my go at each step, with an undo.py.
>
> 1. **Read-only check first.** For each account that owns public items, list:
>    - its full name
>    - its profile visibility
>    - whether it signs in through SSO (SAML), which could overwrite its name
>    - its role
>    - how many public items it owns, by type
>    - which hosted layers have editing on, and who edits them
>
>    Tell me whether ownership of hosted feature layers and map image layers can be changed on our Enterprise 11.5 without breaking URLs, views or Survey123 forms.
> 2. **Propose a plan.** Create a built-in (non-SSO) account:
>    - user name "isdp_publisher"
>    - full name "City of Johannesburg | ISDP"
>    - profile public, with the Joburg logo as its picture, and the description "Published by the City of Johannesburg, City Transformation and Spatial Planning."
>
>    Create a group "ISDP Publishers" with shared update, so current owners can still edit. Never ask me for or print a password. I will set the password myself in the portal.
> 3. **Dry run.** Which items would move to isdp_publisher (public items owned by 10114654, T1-66020500, 10118134, 10114438 and portaladmin), and which would stay because moving could break something: forms, Survey123 layers, items with editing on.
> 4. **Trial on 5 items**, then check signed out that the dataset page shows "City of Johannesburg | ISDP" and that the maps and pages that use them still work.
> 5. **The rest** in batches of 50. Then give me a short summary to paste to my other Claude session.
>
> Change nothing until I say go at each step.
