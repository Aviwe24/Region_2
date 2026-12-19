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
- Licence: the item's "Terms of use" field (licenseInfo), which Hub shows as the licence. It is set separately, so it can wait for Legal without editing descriptions twice.

Licence by source (Legal agreed in a meeting before 19 Dec 2026: CC BY 4.0 for the City's own spatial data; other owners' data uses the owner's terms):
- City planning data (City Transformation and Spatial Planning): CC BY 4.0, credit "City of Johannesburg".
- CGIS base data (cadastre, zoning, property): keep the CGIS GeoLIS terms and credit.
- Third-party data (Gauteng, Stats SA, GCRO and others): the source's own terms and credit.

Prompt to paste:

> Job 11: data date, custodian, update frequency and licence. Same method: backup, dry run, trial, then the rest, with an undo, and wait for my go at each step.
>
> **Part A: description line and credits.**
> 1. Read-only. For each public isdp_publisher item (layers, map and scene services, PDFs, maps and apps, not the CSV and shapefile download copies), collect:
>    - **Data date evidence:** a year or date in the title or description; for layers, the newest date in the data's own date fields, if any; for PDFs, the document's creation date; the item's created date. Mark a plan's end year (like 2040) as not a data date.
>    - **Custodian:** the department that produced it, from tags, folder, title, description or current credits. Use the City department name, or the outside source (Gauteng, Stats SA, GCRO, CGIS) for third-party data.
>    - **Update frequency:** "once-off" for plans, frameworks, policies and reports; "as needed" for living City layers; "yearly" only where the description says so.
>    - **Source group for the licence:** City planning, CGIS, or third party (name it).
>    - The current description start, credits and terms of use.
>
>    Put it in a spreadsheet with a proposed value and a confidence (high, medium, low) for each fact. Don't guess: leave it blank if there's no evidence.
> 2. Proposed first line for descriptions:
>    "Data date: <Month YYYY or YYYY>. Custodian: <department or source>. Updated: <once-off / as needed / yearly>."
>    Proposed credits: "City of Johannesburg, <department>" or the outside source's own credit.
> 3. Dry run: show the new line and credits for every item where date and custodian are high or medium. Download copies get the same values as their parent layer. Low and blank go on a separate list, grouped by department, for me to send to the teams.
> 4. Trial on 5 items, then check signed out that their Data Hub pages show the line and the credit.
> 5. The rest in batches of 50, stopping at the first error.
>
> **Part B: licence. Legal has agreed: CC BY 4.0 for the City's own spatial data; every other owner's data uses that owner's terms.**
> 6. Dry run: show, by source group, how many items would get each licence text in "Terms of use". City data: "CC BY 4.0. Credit: City of Johannesburg." with a link to the licence. CGIS: the CGIS GeoLIS terms. Third party: the owner's own terms and credit. List any third-party item whose owner's terms we don't have, and leave those unchanged.
> 7. Trial on 5, then the rest in batches of 50, after my go.
>
> Keep the rest of each description exactly as it is. Change nothing until I say go at each step.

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
