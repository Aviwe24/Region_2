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
