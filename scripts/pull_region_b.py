#!/usr/bin/env python3
"""Pull Region B (Region 2) wards, zoning and land use from the City of
Johannesburg GeoLIS ArcGIS Server as WGS84 GeoJSON.

Sources (public, anonymous):
- GeoLIS: https://ags.joburg.org.za/server/rest/services (boundary, zoning, land use)
- ISDP:   https://isdp.joburg.org.za/hosting/rest/services (wards; GeoLIS
  Wards 2026 returns no geometry)

Selection rules
- Wards: attribute filter REGION_ID = 2 (Region B) on Wards 2026.
- Zoning / land use: features that spatially intersect the Region B
  boundary (Boundaries layer 0, REGIONID = 'B'). Polygons on the edge are
  kept whole, not clipped, so some extend slightly past the boundary.

Usage: python3 scripts/pull_region_b.py [out_dir]   (default: data/region_b)
"""
import json
import os
import ssl
import sys
import time
import urllib.parse
import urllib.request

BASE = "https://ags.joburg.org.za/server/rest/services"
# GeoLIS "Wards 2026" (Boundaries/12) serves attributes but no geometry, so
# wards come from the same 135-ward dataset on the ISDP portal.
ISDP = "https://isdp.joburg.org.za/hosting/rest/services"
CHUNK = 250      # object ids per request (server max is 1000)
PRECISION = 6    # decimal places for lon/lat (~0.1 m)

_ca = os.environ.get("SSL_CERT_FILE") or (
    "/root/.ccr/ca-bundle.crt" if os.path.exists("/root/.ccr/ca-bundle.crt") else None)
CTX = ssl.create_default_context(cafile=_ca) if _ca else ssl.create_default_context()


def post(url, params, retries=4):
    data = urllib.parse.urlencode(params).encode()
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": "region-b-pull/1.0"})
            with urllib.request.urlopen(req, timeout=180, context=CTX) as r:
                out = json.loads(r.read().decode("utf-8"))
            if "error" in out:
                raise RuntimeError(f"{url}: {out['error']}")
            return out
        except Exception:
            if attempt == retries - 1:
                raise
            time.sleep(2 ** attempt)


def region_b_geometry():
    out = post(f"{BASE}/Boundaries/MapServer/0/query",
               {"where": "REGIONID='B'", "outFields": "*", "returnGeometry": "true", "f": "json"})
    return out["features"][0]["geometry"], out["spatialReference"]


def _round(c):
    if isinstance(c[0], (int, float)):
        return [round(v, PRECISION) for v in c]
    return [_round(x) for x in c]


def _clean_props(props, rename):
    clean = {}
    for k, v in props.items():
        k = k.split(".")[-1] if k.startswith("rgdb.") else k
        k = rename.get(k, k)
        if k in clean:  # joined lookup tables repeat names like OBJECTID
            continue
        clean[k] = v
    return clean


def fetch(path, where="1=1", geometry=None, extra_props=None, rename=None, base_url=BASE):
    url = f"{base_url}/{path}/query"
    base = {"where": where, "f": "json"}
    if geometry is not None:
        geom, sr = geometry
        base.update({"geometry": json.dumps(geom), "geometryType": "esriGeometryPolygon",
                     "inSR": json.dumps(sr), "spatialRel": "esriSpatialRelIntersects"})
    ids = sorted(post(url, {**base, "returnIdsOnly": "true"}).get("objectIds") or [])
    feats = []
    for i in range(0, len(ids), CHUNK):
        chunk = ids[i:i + CHUNK]
        gj = post(url, {"objectIds": ",".join(map(str, chunk)), "outFields": "*",
                        "returnGeometry": "true", "outSR": "4326", "f": "geojson"})
        for f in gj.get("features", []):
            if f.get("geometry"):
                f["geometry"]["coordinates"] = _round(f["geometry"]["coordinates"])
            f["properties"] = {**_clean_props(f.get("properties") or {}, rename or {}),
                               **(extra_props or {})}
            f.pop("id", None)
            feats.append(f)
        print(f"  {path}: {len(feats)}/{len(ids)}", file=sys.stderr)
    if len(feats) != len(ids):
        raise RuntimeError(f"{path}: got {len(feats)} of {len(ids)} features")
    return feats


def write(out_dir, name, feats, source):
    fc = {"type": "FeatureCollection",
          "name": name,
          "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"}},
          "metadata": {"source": source, "region": "Region B (Region 2), City of Johannesburg",
                       "retrieved": time.strftime("%Y-%m-%d")},
          "features": feats}
    p = os.path.join(out_dir, f"{name}.geojson")
    with open(p, "w", encoding="utf-8") as fh:
        json.dump(fc, fh, separators=(",", ":"), ensure_ascii=False)
    print(f"wrote {p}: {len(feats)} features, {os.path.getsize(p) / 1e6:.1f} MB", file=sys.stderr)


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "data/region_b"
    os.makedirs(out_dir, exist_ok=True)
    rb = region_b_geometry()

    write(out_dir, "region_b_boundary",
          fetch("Boundaries/MapServer/0", where="REGIONID='B'"),
          f"{BASE}/Boundaries/MapServer/0 (Admin Regions 2016)")
    wards = fetch("Regions_and_Wards_MIL1/MapServer/1", where="REGION_ID=2", base_url=ISDP)
    # cross-check the ward list against GeoLIS Wards 2026
    geolis = post(f"{BASE}/Boundaries/MapServer/12/query",
                  {"where": "REGION_ID=2", "outFields": "WARD_ID", "returnGeometry": "false", "f": "json"})
    expected = sorted(f["attributes"]["WARD_ID"] for f in geolis["features"])
    got = sorted(f["properties"]["WARD_ID"] for f in wards)
    if got != expected:
        raise RuntimeError(f"ward mismatch ISDP={got} GeoLIS={expected}")
    write(out_dir, "region_b_wards_2026", wards,
          f"{ISDP}/Regions_and_Wards_MIL1/MapServer/1 (CoJ_Ward; matches GeoLIS Wards 2026)")

    zoning = {"region_b_zoning_use_zones": (6, "Use Zone - A Series"),
              "region_b_zoning_density_zones": (9, "Density Zones"),
              "region_b_zoning_height_zones": (10, "Height Zone")}
    for name, (lyr, title) in zoning.items():
        write(out_dir, name, fetch(f"Zoning/MapServer/{lyr}", geometry=rb),
              f"{BASE}/Zoning/MapServer/{lyr} ({title})")

    landuse = []
    for lyr in range(1, 13):
        meta = post(f"{BASE}/UrbanPlanning/MapServer/{lyr}", {"f": "json"})
        cat = meta["name"].replace("GTI Land Use - ", "")
        landuse += fetch(f"UrbanPlanning/MapServer/{lyr}", geometry=rb,
                         extra_props={"CATEGORY": cat, "SOURCE_LAYER": lyr})
    write(out_dir, "region_b_land_use_gti", landuse,
          f"{BASE}/UrbanPlanning/MapServer/1-12 (GTI Land Use points)")


if __name__ == "__main__":
    main()
