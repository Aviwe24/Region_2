# Job 9: Erven link to CGIS live, then topics

Paste part A first. Paste part B when part A is done. Neither needs a file.

---

## Part A: point "View erven" to CGIS live data (paste this)

> Job 9A. No files from me. Same method as before: back up first, a dry run, wait for my go, then check it signed out, and write an undo.py.
>
> 1. Some pages link to ISDP's hosted copy of the CGIS cadastre instead of CGIS's live service:
>    - the ISDP Data Site home page, which has a "View erven" button
>    - the Data Hub page, a6541df8fcc44a46a75c4cdb934d80db
>    - the Core Datasets page, 59c554aad222417eabf5666286422a9f
>
>    The copies are Erven 950e1efaff8548979864e3c6dad4a133 and Township ae911d9209c54871aabbeb925a3a66fc. Find every link to them, and to Parent Farms d57ec51980d140a6b117c07e8a72d5b6 and Farm Portions a9476a4fc6e3428e9c1e5a7c628b8676. Change each link to the CGIS live Property item 516af3d0d9224ff0afc7a620807a89c3, using the same link format: #/isdp-data-site/datasets/<id>/about. The zoning and street address buttons already point to live CGIS layers, so leave them.
> 2. Check that 516af3d0… opens signed out on the Data Hub and shows stands when you zoom in.
> 3. After the links are changed, check that nothing public uses the 4 hosted copies: no page, map or app, and no Arcade FeatureSetByPortalItem. Then change all 4 to organisation only. Keep groups and delete nothing.
> 4. Show me the old and new links in the dry run before changing anything.
>
> At the end, give me a short summary to paste to my other Claude session.

---

## Part B: topics (paste this after part A)

> Job 9B: topics. No files from me. Same method: back up first, a dry run, a trial, then the rest, waiting for my go at each step, with an undo.py.
>
> **Goal.** Every public map layer, download (CSV or shapefile) and plan document gets one main topic, plus at most two more, as a portal category. Images, site pages, forms, Esri-owned items and apps get no topic.
>
> **The 14 topics.** Create each as /Categories/<Topic name>, spelled exactly as below.
> 1. Spatial Plans and Policies: the SDF, nodal policy, regional plans, area frameworks, precinct plans, and City policies and by-laws, with their layers and documents.
> 2. Land Use and Zoning: land use scheme zones and controls, amendment schemes, building lines, and height and density zones.
> 3. Property and Land: erven, townships, farm portions, agricultural holdings, sectional schemes, servitudes and property sales.
> 4. Boundaries: City, region, ward, voting district, suburb and neighbourhood boundaries.
> 5. Transportation: roads; BRT, bus, taxi and rail routes; stations and ranks; cycling and walking networks.
> 6. Water and Sanitation: water and sewer networks, stormwater, depots and reservoirs.
> 7. Energy, Waste and Infrastructure: electricity supply areas, waste facilities and services, and capital projects.
> 8. Environment: open space, parks, rivers, wetlands, conservation areas, air quality and environmental records.
> 9. Climate Change and Resilience: flood lines, heat, dolomite and sinkholes, disaster risk, and rooftop solar potential.
> 10. Housing and Human Settlements: informal settlements, inclusionary and social housing, and housing programmes.
> 11. Community and Social Facilities: health, education, safety, community and religious facilities.
> 12. Population and Wellbeing: census and population figures, ward and region profiles, and the Quality of Life Index.
> 13. Economy, Tourism and Heritage: informal trade, industrial nodes, business data, tourism routes, heritage sites and public art.
> 14. Basemaps, Imagery and 3D: contours, aerial imagery, building footprints and 3D city models.
>
> **Subtopics, only under Spatial Plans and Policies.** Create each as /Categories/Spatial Plans and Policies/<Subtopic>:
> - SDF and citywide policy
> - Regional plans
> - Area frameworks (SAFs and UDFs)
> - Precinct plans
> - Programmes and case studies
> - City policies and by-laws
> - Archive
>
> **Rules**
> - **Plans:** a plan's layers and documents go to Spatial Plans and Policies, even when they show transport or zoning. The citywide source layer, such as Zoning or BRT Routes, goes to its subject topic.
> - **Downloads:** each CSV or shapefile takes the topic of the layer it was made from. The title starts with the layer's name.
> - **Development Programs pages:** studies, case studies, presentations and guides from these pages go to Programmes and case studies, with their subject as a second topic.
> - **Archived plans** go to Archive.
> - **Gauteng live layers** (rivers, wetlands, buffers, EMF zones) go to Environment. The floodlines go to Climate Change and Resilience.
> - **Existing categories:** keep the old ones (Urban Planning, Climate Change and so on) for now, and add the new ones beside them. The old ones come off in a later step.
>
> **Steps**
> 1. Back up the current category list and every public item's categories.
> 2. Export all public items and propose a topic for each, using title, type, tags, description, existing categories and which page links to it. Give each a confidence: High, Medium or Low. Show me a summary by topic and every Medium and Low row. Change nothing.
> 3. When I approve, create the categories and apply them to 20 items: 2 from each of the 10 largest topics. Give me the Data Hub search link for each of those topics so I can check.
> 4. When I approve, apply the rest in batches of 50. Then give me a summary: items changed, any failures, and the count per topic.
> 5. Write the new "Browse by topic" text for the Data Hub page: one line and one link per topic, in the same link format as the current section. Show it to me and don't change the page until I approve.
