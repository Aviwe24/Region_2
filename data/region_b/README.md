# Region B (Region 2): wards, zoning and land use

GeoJSON in WGS84 (lon/lat, 6 decimals). Pulled on 2026-12-16 with
`python3 scripts/pull_region_b.py`; run it again to refresh.

Region 2 is **Region B** of the City of Johannesburg (`REGION_ID = 2`,
`REGIONID = 'B'`), 149.4 km².

| File | Features | Geometry | Source layer |
|---|---|---|---|
| `region_b_boundary.geojson` | 1 | Polygon | GeoLIS Boundaries/0 Admin Regions 2016 |
| `region_b_wards_2026.geojson` | 12 | Polygon | ISDP Regions_and_Wards_MIL1/1 CoJ_Ward |
| `region_b_zoning_use_zones.geojson` | 9,933 | Polygon | GeoLIS Zoning/6 Use Zone (A Series) |
| `region_b_zoning_density_zones.geojson` | 9,285 | Polygon | GeoLIS Zoning/9 Density Zones |
| `region_b_zoning_height_zones.geojson` | 5,809 | Polygon | GeoLIS Zoning/10 Height Zone |
| `region_b_land_use_gti.geojson` | 4,382 | Point | GeoLIS UrbanPlanning/1–12 GTI Land Use |

GeoLIS = `https://ags.joburg.org.za/server/rest/services`,
ISDP = `https://isdp.joburg.org.za/hosting/rest/services`.

## Notes
- **Wards:** wards 68, 69, 82, 86, 87, 88, 90, 98, 99, 102, 104 and 117.
  - GeoLIS "Wards 2026" returns attributes without geometry, so the shapes come from ISDP's copy of the same 135-ward dataset.
  - The script checks that both sources list the same Region B wards, and the wards' combined area equals the region's.
- **Zoning and land use:** these are features that *intersect* the Region B boundary. Edge polygons are kept whole, not clipped, so some extend a little past the boundary.
- **Zoning fields:**
  - `USE_ZONE`, `DENSITY_ZONE` and `HEIGHT_ZONE` hold the town-planning codes, e.g. `ZRES01`, `DERF`, `HH0`.
  - `ZONE_DESC` holds the description.
  - `TPS_NAME` holds the Town Planning Scheme.
  - This is zoning *information*: interpreting it needs a town planner or the scheme itself.
- **Land use (GTI):** these are classified points, not a full land-use coverage.
  - The 12 categories are Industrial, Transport, Recreation and Leisure, Education, Utilities and Infrastructure, Community Services, Health Care Facilities, Institutions, Tourism, Conservation, Mining and Agriculture.
  - There is no residential or retail category. Use the zoning layers for those.
  - `CATEGORY` names the source sublayer, while `MAIN_CLASS` and `SUB_CLASS` give the detailed class.
