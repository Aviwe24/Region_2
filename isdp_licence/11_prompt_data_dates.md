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

Prompt to paste (version 2, after red-team review on 19 Dec 2026):

> Job 11: date, custodian, update frequency and licence on public items. Same method: backup, dry run, trial, then the rest, with an undo, and wait for my go at each step.
>
> **Scope.** Public items owned by isdp_publisher: layers, map and scene services, PDFs and other documents, maps and apps. CSV and shapefile download copies take their parent's values; list any copy whose parent you can't find. Leave out: forms and Survey123 layers, Hub sites, pages and images, Valuation Purchases (3 items) and Disaster Management Incidents.
>
> **Safety rules for every step.**
> - Back up each item's description, credits and terms of use exactly as they are (raw HTML) before any change. Undo puts back the exact original.
> - Insert, don't rewrite: the new line goes at the top of the description; the rest stays byte-for-byte the same. If an item already has a line starting "Data date:" or "Published:", replace that line instead of adding a second one, so a rerun is safe.
> - Don't overwrite existing terms of use that already name a third-party source (for example the 6 Gauteng items). Show them to me instead.
> - Don't download whole datasets to find dates. For layers on ags.joburg.org.za (CGIS), don't query the data at all. For our own hosted layers, use one statistics query (max of each date field) per layer.
> - Don't add a disclaimer or change summaries, titles or tags.
>
> **Part A: description line and credits.**
> 1. Read-only. For each item, collect with the evidence and a confidence (high, medium, low):
>    - **Date.** For data: the newest date in the layer's own date fields, or a date stated in the description or title. For documents: the date on the document (approval or publication date), or the PDF's creation date (medium at best). The item's created date is low confidence only. A plan's end year (like 2040) is never a date.
>    - **Custodian.** First propose one fixed list of custodian names (City departments and outside sources) and show it to me before using it, so names are spelled one way. Then assign one per item from tags, folder, title, description or credits.
>    - **Update frequency.** "once-off" for plans, frameworks, policies and reports; "maintained by CGIS" for CGIS live layers; "as needed" for other living City layers; "yearly" only where the description says so.
>    - **Source group.** City own data, CGIS, City data built mostly on CGIS base data (cadastre, zoning, property), or third party (name it). An item with OpenStreetMap locations is marked "OSM".
>    - The current first 200 characters of the description, the credits and the terms of use.
>
>    Put it all in one spreadsheet. Leave a value blank if there's no evidence; don't guess.
> 2. Proposed first line:
>    - data: "Data date: <Month YYYY or YYYY>. Custodian: <name>. Updated: <frequency>."
>    - documents: "Published: <Month YYYY or YYYY>. Custodian: <name>. Updated: once-off."
>
>    Proposed credits: "City of Johannesburg, <department>" or the source's own credit.
> 3. Dry run: show the line and credits for items where date and custodian are both high or medium. Everything else goes on a separate list, grouped by custodian, for me to send to the teams. Give me the counts.
> 4. Trial on 5 different kinds of item. Check signed out that the Data Hub page shows the line at the top, the credit, and the rest of the description unchanged.
> 5. The rest in batches of 50, stopping at the first error.
>
> **Part B: terms of use (licence).** Legal agreed: CC BY 4.0 for the City's own data; other owners' data uses the owner's terms. Use exactly these texts:
> - **City own data:** "Licence: Creative Commons Attribution 4.0 (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/. Credit: City of Johannesburg."
> - **CGIS, and City data built mostly on CGIS base data:** keep the CGIS GeoLIS terms and the credit "Copyright and all rights reserved by the City of Joburg". Don't apply CC BY.
> - **GCRO Quality of Life:** "GCRO Quality of Life Survey data, used under Creative Commons Attribution (CC BY). Credit: Gauteng City-Region Observatory (GCRO), Quality of Life Survey 2023-2024, Round 7. DOI: https://doi.org/10.25828/v2ky-v879" (for 2020/21 data: "Quality of Life Survey 2020-2021, Round 6. DOI: https://doi.org/10.25828/wemz-vf31").
> - **Stats SA:** "Source: Statistics South Africa (Stats SA). Processed independently by the City of Johannesburg; the analysis is the City's, not Stats SA's. Free to use with this credit. The data may not be sold without Stats SA's permission."
> - **Gauteng GIS portal layers:** leave their existing terms. Never make copies or downloads of them.
> - **Department of Basic Education (Schools):** "Source: Department of Basic Education, EMIS school masterlist. Used under Creative Commons Attribution (CC BY). Credit: Department of Basic Education."
> - **Higher Education and Training registers, Gauteng Department of Health lists:** "Source: <department> <list and year>. Shown for information; credit the department. The official list is the department's."
> - **OpenStreetMap (Tertiary Education Facilities, Public Hospitals):** "Contains OpenStreetMap data © OpenStreetMap contributors. This layer is available under the Open Database Licence (ODbL), https://opendatacommons.org/licenses/odbl/." plus the department's credit. Don't apply CC BY.
> - **Ward and Region Profiles (S&P figures):** "City of Johannesburg figures: CC BY 4.0. S&P Global figures: Source: South Africa Regional eXplorer v2823. Data compiled on 8 Oct 2026. © 2026 S&P Global; used with credit and not covered by the CC BY licence." plus the existing GCRO and Stats SA credits.
> - **Mixed sources:** list every source and use the strictest terms. **Any other source:** leave unchanged and list it for me.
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
