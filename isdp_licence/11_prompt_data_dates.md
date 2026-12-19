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
- Licence: the item's "Terms of use" field (licenseInfo), which Hub shows as the licence. It is set separately from the description.

Licence by source (Legal agreed in a meeting before 19 Dec 2026: CC BY 4.0 for the City's own spatial data; other owners' data uses the owner's terms):
- City planning data (City Transformation and Spatial Planning): CC BY 4.0, credit "City of Johannesburg".
- CGIS base data (cadastre, zoning, property): keep the CGIS GeoLIS terms and credit.
- Third-party data (Gauteng, Stats SA, GCRO and others): the source's own terms and credit.

What ISDP holds now (signed-out check, 19 Dec 2026, isdp_publisher's 1,363 public items):
- 637 main items (280 PDFs, 233 feature services, 39 web maps, 33 map services, 10 scene services, 42 others) and 726 CSV/shapefile download copies with a parent. 3 download items have no parent link: "SDF 2040 (2024) Shapefiles (download)", "Johannesburg in numbers: data (CSV)", "Region profiles in numbers: data (CSV)".
- No item has a "Data date:" or "Published:" line yet.
- Credits: 360 main items say only "City of Johannesburg", with no department. 132 say City Transformation and Spatial Planning. The rest name 20+ departments and sources, spelled many ways.
- Terms of use: 540 main items carry one City text: "This dataset is published by the City of Johannesburg for information purposes only. It remains the property of the City of Johannesburg and is subject to State copyright. It may not be redistributed to third parties without the written consent of the data custodian. The City gives no warranty as to accuracy, completeness or fitness for any particular purpose, and accepts no liability arising from its use." Its "may not be redistributed" sentence contradicts CC BY 4.0; its no-warranty sentence is worth keeping. 48 have no terms; the rest have item-specific text.
- Services: 156 hosted on ISDP, 115 on ags.joburg.org.za, 6 on the Gauteng GIS portal, 1 on the Chief Surveyor-General's server (csggis.dlrrd.gov.za). ags folders: Property 24, Environmental 16, CityServices 15, TransportationMaster 15, Zoning 14, Boundaries 11, Topography 7, InnerCity 3, Internal_City_Services 3, ValuationPurchases 3, BaseMap, Outdoor_Advertising, Development_Planning, AdvancedHighQualityPrinting 1 each. So ags is CGIS's server, not only CGIS's data.
- OpenStreetMap is used in 5 items: Railway Stations, Region G Transport Master Plan, Heritage Sites, Plaques and Public Art, Public Hospitals, Tertiary Education Facilities.
- Other outside sources: SAPS (Police Precincts, Police Stations, Crime Statistics by Police Precinct); National Treasury and SARS Spatial Tax Panel (Formal Jobs 2014-2025, and the "in numbers" tables); AfriGIS via CGIS (Restaurants, whose terms say "view only" although it is a public layer); Chief Surveyor-General (Property Viewer Layer, whose terms wrongly say it is City property).

Prompt to paste (version 3, 19 Dec 2026):

> Job 11: date, custodian, update frequency and licence on public items. Same method: backup, dry run, trial, then the rest, with an undo, and wait for my go at each step.
>
> **Scope.** isdp_publisher's 637 public main items (280 PDFs, 233 feature services, 39 web maps, 33 map services, 10 scene services and 42 others). The 726 CSV and shapefile download copies take their parent's values. These 3 have no parent link, so treat them as main items: "SDF 2040 (2024) Shapefiles (download)", "Johannesburg in numbers: data (CSV)", "Region profiles in numbers: data (CSV)". Leave out: Valuation Purchases (3 items) and Disaster Management Incidents. If your counts differ from mine, stop and tell me.
>
> **Safety rules for every step.**
> - Back up each item's description, credits and terms of use exactly as they are (raw HTML) before any change. Undo puts back the exact original.
> - Insert, don't rewrite: the new line goes at the top of the description; the rest stays byte-for-byte the same. If an item already has a line starting "Data date:" or "Published:", replace it instead of adding a second one.
> - Don't download whole datasets. Don't query layers on ags.joburg.org.za, gisportal.gauteng.gov.za or csggis.dlrrd.gov.za at all. For layers hosted on ISDP, one statistics query (max of each date field, ignoring editor-tracking fields) per layer.
> - Don't change summaries, titles or tags.
>
> **Part A: description line and credits.**
> 1. Read-only. For each item, collect with the evidence and a confidence (high, medium, low):
>    - **Date.** Data: the newest date in the layer's own date fields, or a date stated in the description or title. Documents: the approval or publication date on the document, or the PDF's creation date (medium at best). The item's created date is low only. A plan's end year (like 2040) is never a date.
>    - **Custodian.** Use only names from this list: City Transformation and Spatial Planning; Corporate Geo-Informatics (CGIS); Environment and Infrastructure Services Department (EISD); Transportation Department; Johannesburg City Parks and Zoo (JCPZ); Emergency Management Services (EMS); Disaster Management; City Power; Johannesburg Water; Johannesburg Roads Agency (JRA); Johannesburg Development Agency (JDA); Arts, Culture and Heritage; Community Development; Health; and outside sources: GCRO; Stats SA; Gauteng Office of the Premier (with the department); Gauteng Department of Health; Department of Basic Education; Department of Higher Education and Training; SAPS; National Treasury and SARS (Spatial Tax Panel); Chief Surveyor-General; S&P Global. Development Planning and Metropolitan Planning count as City Transformation and Spatial Planning. For the 360 items credited only "City of Johannesburg", decide from the topic category, folder and description; items in the Spatial Plans and Policies or Urban Planning topics are City Transformation and Spatial Planning unless the text names another department. If an item fits none, leave it blank and list it, with your suggested name.
>    - **Update frequency.** "once-off" for plans, frameworks, policies, by-laws and reports; "maintained by CGIS" for ags layers in the Property, Zoning, Boundaries, Topography and BaseMap folders; "as needed" for other living City layers; "yearly" only where the description says so.
>    - **Source group** (for Part B): City own; CGIS base (ags folders Property, Zoning, Boundaries, Topography, BaseMap, and anything built mostly on cadastre, zoning or property data); or a named outside source. Items using OpenStreetMap are marked OSM. Items with several sources are marked mixed, listing each.
>    - Current first 200 characters of the description, credits and terms of use.
>
>    One spreadsheet. Leave a value blank if there's no evidence; don't guess.
> 2. Proposed first line: data: "Data date: <Month YYYY or YYYY>. Custodian: <name>. Updated: <frequency>." Documents: "Published: <Month YYYY or YYYY>. Custodian: <name>. Updated: once-off." Proposed credits: "City of Johannesburg, <department>" or the outside source's own credit.
> 3. Dry run: show the line and credits for items where date and custodian are both high or medium. Everything else goes on a separate list, grouped by custodian, for me to send to the teams. Give me the counts.
> 4. Trial on 5 different kinds of item. Check signed out that the Data Hub page shows the line at the top, the credit, and the rest of the description unchanged.
> 5. The rest in batches of 50, stopping at the first error.
>
> **Part B: terms of use (licence).** Legal agreed: CC BY 4.0 for the City's own data; other owners' data uses the owner's terms. Use exactly these texts:
> - **City own data** (replaces the "for information purposes only ... may not be redistributed" text on these items): "Licence: Creative Commons Attribution 4.0 (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/. Credit: City of Johannesburg. The City gives no warranty as to accuracy, completeness or fitness for any particular purpose, and accepts no liability arising from its use."
> - **CGIS base data:** "Copyright and all rights reserved by the City of Joburg. Shown for information; it may not be redistributed without the written consent of Corporate Geo-Informatics (CGIS). The City gives no warranty as to accuracy, completeness or fitness for any particular purpose, and accepts no liability arising from its use." Keep any item-specific CGIS text that is stricter.
> - **GCRO Quality of Life:** "GCRO Quality of Life Survey data, used under Creative Commons Attribution (CC BY). Credit: Gauteng City-Region Observatory (GCRO), Quality of Life Survey 2023-2024, Round 7. DOI: https://doi.org/10.25828/v2ky-v879" (2020/21 data: "Quality of Life Survey 2020-2021, Round 6. DOI: https://doi.org/10.25828/wemz-vf31").
> - **Stats SA:** "Source: Statistics South Africa (Stats SA). Processed independently by the City of Johannesburg; the analysis is the City's, not Stats SA's. Free to use with this credit. The data may not be sold without Stats SA's permission."
> - **Spatial Tax Panel:** "Source: National Treasury and SARS, Spatial Tax Panel (SEAD-SA). Not official statistics of National Treasury or SARS. Credit the source when you use it."
> - **SAPS:** "Source: South African Police Service (SAPS). Shown for information; credit SAPS. The official figures are SAPS's." Keep the version and date already in the text.
> - **Department of Basic Education (Schools):** "Source: Department of Basic Education, EMIS school masterlist. Used under Creative Commons Attribution (CC BY). Credit: Department of Basic Education."
> - **Department of Higher Education and Training, Gauteng Department of Health:** "Source: <department>, <list and year>. Shown for information; credit the department. The official list is the department's."
> - **OpenStreetMap (Railway Stations, Region G Transport Master Plan, Heritage Sites Plaques and Public Art, Public Hospitals, Tertiary Education Facilities):** add "Contains OpenStreetMap data © OpenStreetMap contributors, available under the Open Database Licence (ODbL), https://opendatacommons.org/licenses/odbl/." For the 3 point layers mostly from OSM (Railway Stations, Public Hospitals, Tertiary Education Facilities) the whole layer is ODbL, not CC BY. For the other 2, show me how much is OSM before choosing.
> - **Ward and Region Profiles:** "City of Johannesburg figures: CC BY 4.0. S&P Global figures: Source: South Africa Regional eXplorer v2823. Data compiled on 8 Oct 2026. © 2026 S&P Global; used with credit and not covered by the CC BY licence." plus its existing GCRO and Stats SA credits.
> - **Leave unchanged and list for me:** the 6 Gauteng GIS portal layers (already correct), Restaurants (AfriGIS), Property Viewer Layer (Chief Surveyor-General), and any source not named above.
> - **Mixed sources:** list every source and use the strictest terms.
> 6. Dry run: counts by source group, and the full list with old and new terms of use.
> 7. Trial on 5, then the rest in batches of 50, after my go.
>
> Change nothing until I say go at each step.

## Third-party terms checked

### GCRO Quality of Life Survey (checked 19 Dec 2026 on DataFirst, GCRO's official distributor)
- Round 7 (2023/24) and Round 6 (2020/21), public-access data: "Public access data for use under a Creative Commons CC-BY (Attribution-only) License."
  - Round 7: https://www.datafirst.uct.ac.za/dataportal/index.php/catalog/995/study-description
  - Round 6: https://www.datafirst.uct.ac.za/dataportal/index.php/catalog/874/study-description
- The separate "Restricted-Access Data" versions (catalog 875 and 996) are not public data. ISDP must not publish them.
- GCRO's own website shows no licence on its QoL, datasets or map pages.
- Terms of use text for ISDP's GCRO items:
  "GCRO Quality of Life Survey data, used under Creative Commons Attribution (CC BY). Credit: Gauteng City-Region Observatory (GCRO), Quality of Life Survey 2023-2024, Round 7. DOI: https://doi.org/10.25828/v2ky-v879"
  For Round 6 items, use "Quality of Life Survey 2020-2021, Round 6. DOI: https://doi.org/10.25828/wemz-vf31".
- Items: Quality of Life Index 2023/24 by Ward (dbde926f, with its CSV, shapefile and web map), Quality of Life by Ward 2020/21 and 2023/24 (d7461ea9). Ward and Region Profiles (c49b9e39) mixes GCRO with S&P Global ReX figures, so it keeps its own terms.

### Gauteng Provincial Government GIS portal (checked 19 Dec 2026, terms attached to each item on gisportal.gauteng.gov.za)
- Licence: limited, non-exclusive, revocable. Viewing and embedding "for a publicly accessible, non-commercial service" via approved methods (the API) is allowed.
- Not allowed: copying, caching or downloading to create a separate database, map or service; redistributing, or offering it "as a stand-alone data set or service to third parties".
- Credit required: "Maps © Office of the Premier", "Data © GPG Departments, Agencies and Municipalities" (each item names the department).
- ISDP today complies: the 6 Gauteng items (Wetland Buffers, EMF Zones, Rivers, Wetlands, River Buffers, Critical Biodiversity Areas) are live links to Gauteng's services, already carry Gauteng terms and credit, and have 0 download copies on ISDP. Rule: never make ISDP copies or downloads of these. The permission letter to Gauteng is still worth sending.

### Statistics South Africa (checked 19 Dec 2026, the standard notice in Stats SA publications, e.g. Stats in Brief 2022)
- "Users may apply or process this data, provided Statistics South Africa (Stats SA) is acknowledged as the original source of the data; that it is specified that the application and/or analysis is the result of the user's independent processing of the data; and that neither the basic data nor any reprocessed version or application thereof may be sold or offered for sale in any form whatsoever without prior permission from Stats SA."
- So: free reuse allowed with credit, a note that the City processed it, and no selling. Not CC BY, because of the no-sale condition.
- Terms of use text for ISDP's Stats SA items: "Source: Statistics South Africa (Stats SA). Processed independently by the City of Johannesburg; the analysis is the City's, not Stats SA's. Free to use with this credit. The data may not be sold without Stats SA's permission."
- Items: Census 2022 Population by Ward (92bd7eff), Population Projections 2027-2031 (3423b681). Mixed-source items (Johannesburg in numbers, Region profiles in numbers, Ward and Region Profiles) list every source and the strictest terms.

### Department of Basic Education, school masterlist (checked 19 Dec 2026)
- DataFirst, the official distributor of the 2020 and 2023 masterlists: "Public access data for use under a Creative Commons CC-BY (Attribution-only) License." Citation: "South African Department of Basic Education. Master List of Schools 2023 [dataset]. DOI: https://doi.org/10.25828/1f7t-hn28"
- ISDP's Schools layer (72586cc5) uses the 2025 masterlist from education.gov.za. That page only shows "Copyright: Department of Basic Education", with no reuse terms. Treat it as CC BY with credit, like the published versions, and ask DBE EMIS to confirm for 2025.

### Department of Higher Education and Training registers
- The registers of private higher education institutions and private colleges are public registers under the Higher Education Act, published for public inspection. No licence is stated, only a disclaimer about accuracy. Credit DHET and say the list may not be current.

### OpenStreetMap (found in this check)
- Tertiary Education Facilities (eaf7ebe6) and Public Hospitals (1a8d701b) use OpenStreetMap for some locations. OSM is ODbL (share-alike). These 2 layers can't be CC BY 4.0. Terms: "Contains OpenStreetMap data © OpenStreetMap contributors, available under the Open Database Licence (ODbL)", and the layer as a whole is under ODbL.

### S&P Global Regional eXplorer (ReX), checked again 19 Dec 2026
- How ISDP uses it: Ward and Region Profiles (c49b9e39) holds a few headline ReX figures (population, households, GDP, income, dwellings, services, 2015-2025) for the 7 regions and the City only, 8 rows. No ward figures, and no ReX database or time series is published as a download. Its Sources table credits ReX v2823 (data compiled 8 Oct 2026).
- How the City's IDP uses it: both IDPs on ISDP publish ReX figures in charts and tables with the credit "Source: South Africa Regional eXplorer v2686. Data compiled on 15 Dec 2025. 2025 S&P Global." The 2026/27 IDP (43292176) has 38 such credits; the 2025/26 draft (dfef2848) has 24.
- So ISDP's use matches the City's own practice: summary figures, credited. Not a problem.
- Licence: the ReX figures are not the City's to open-license. The profiles layer's terms say the CC BY 4.0 licence covers the City's own figures only, and the ReX figures stay © S&P Global, used with credit. Credit in the IDP's form: "Source: South Africa Regional eXplorer v2823. Data compiled on 8 Oct 2026. © 2026 S&P Global."

### Gauteng Department of Health
- Public Hospitals and Public Clinics use the department's facility lists (2017 and 2022/23). No licence was found. Credit the department; ask it for permission like the Gauteng letter.

## Review of step 1 (data_dates.xlsx, 615 items), 19 Dec 2026
- The PC session ran an earlier version of the prompt: label "Source:" instead of "Custodian:", "Data date:" on PDFs, Valuation Purchases (5 items) and Disaster Management Incidents included, 20 item types left out (Layouts, Excel, PowerPoint, file geodatabases, geoprocessing services, map package).
- About 116 descriptions already hold a metadata block ("Data owner:", "Data version:", "Update frequency:", "Source:"). The new line must match it, not contradict it.
- "yearly" (18 items) came from "Source updated about every 12 months; this copy is a snapshot". The ISDP copy is not updated yearly.
- Inclusionary Housing Applications: proposed October 2026 (extract date); the data runs "to 30 June 2026". Archived Region B plan areas: proposed December 2026 (drawing date); the plans are 2008 to 2016.
- 179 items have no custodian. Folder names settle most: Unbundled_Property, Unbundled_Zoning, Unbundled_Boundaries (CGIS); Unbundled_Transport and Unbundled_Transportation_Master (Transportation Department); Unbundled_Environmental (EISD). The 6 Gauteng layers got "Maps © Office of the Premier" as a department.
- CGIS layers got "as needed" instead of "maintained by CGIS".
- Spot-check of 6 PDFs against their first pages: year right on 3, no date printed on 2, wrong year on 1 (Biogas Plant Business Model: PDF April 2025, document April 2024). So read the date printed on the document first, and use the PDF creation year only as a fallback.

## City entities: what the benchmark portals do (checked 19 Dec)

- Toronto (checked on its CKAN API): 528 of 557 datasets use the one Open Government Licence – Toronto. The TTC, Toronto Police, Toronto Public Library, Toronto Parking Authority and Toronto Community Housing data all use it too.
- Singapore (checked on its licence page): the one Singapore Open Data Licence defines "Agency" as government ministries and departments "or the Statutory Board providing the dataset". Users must credit the agency that provided the data.
- London, DC, NYC: not checked.
- Lesson for ISDP: one City licence (CC BY 4.0) for the entities too, with the entity named as the source. Do this once Legal confirms the approval covers the entities. Until then, use the interim attribution text.

## Consultant and developer documents: who they were prepared for (read 19 Dec)

| Item | Prepared by | Prepared for | Group |
|---|---|---|---|
| Frankenwald UDF (e6f85bf2) | Urban Dynamics Gauteng | Frankenwald Developments (Pty) Ltd | c, developer |
| Frankenwald / Bankenveld masterplan (37f4e3e4) | not printed | Eris Property Group & Calgro M3 Joint Venture | c, developer |
| Glenadrienne Precinct Plan (6dcaf90f) | Urban Terrain | "the relevant land owners" (no names) | c, developer |
| Southern Farms UDF (3b0831e1, 16155203) | Valumax Naturena (© Valumax) | JPC and the City; joint venture | e, to decide |
| Marlboro South Investment Framework (9ccac009) | ADePCo | JDA | b, entity |
| Marlboro South Implementation Strategy (8886b14a) | KPMG (2017 draft extract) | not printed; addresses the City's Economic Development Department | a, probably City; confirm |
| Marlboro South (8f46e29f) | research series | © City of Johannesburg 2016 | City own |

Glenadrienne PDF, page 1: a hidden text layer (not visible on the page) holds an unrelated Urban Terrain quotation with private people's names and personal email addresses. Anyone can copy or search it. It needs replacing with a cleaned PDF (POPIA).

## City Spatial Data Inventory 2024 (uploaded 19 Dec; not stored here: it holds staff contact details)

Lists each department's or entity's layers with an access level: P = public, C = City and municipal entities only, I = internal.
Owners: JPC, EISD, Joburg Water, City Parks (JCPZ), Pikitup, Disaster Management (EMS), City Power, CGIS, Transportation, JRA, JMPD, Community Development, Health.

Public ISDP layers that the inventory marks C or I:
- Council Owned Land (JPC, C)
- City Power: Areas of Supply, Eskom Area of Supply, Depot Areas (all City Power layers are C)
- JRA Stormwater Pipes and Nodes (C); JRA Stormwater Pipes is a Part B trial item
- Water Depots, Joburg Water Depot Offices (JW Depots, C)
- City Parks Tree Register (Street Trees, C)
- EMS Fire Stations, EMS Be Safe Centres, Risk Assessments (C)
- Air Pollution Sources and 5 other Air Pollution layers (Air pollution sources, C)
- Illegal Dumping Heatmap, Illegal Dumping Sites Region F (Pikitup, I)
- BRT routes and stations, 8 or more layers (Transportation, C)
To check: whether each owner has since agreed to publish (the inventory is from 2024), or whether these should be hidden.
