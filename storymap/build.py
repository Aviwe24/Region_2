"""Build the Inclusionary Housing story map page from the repo's map layers.

Reads ../Regions.json and ../NodalReview.json (GeoJSON, WGS84), simplifies
both layers into SVG paths, measures how much of each region falls inside
each Nodal Review zone, and writes index.html from template.html.

Run from anywhere:  python3 storymap/build.py
Needs numpy only.
"""

import json
import math
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent

# Display canvas (SVG user units) and simplification tolerance in those units.
CANVAS_W = 700
PAD = 8
TOLERANCE = 0.45
MIN_RING_AREA = 1.5  # drop slivers smaller than this (square units)

# Raster cell size in metres for the region x zone overlay.
CELL_M = 40

# Nodal Review zones in order of intended development intensity, with the
# stable keys the page uses. Names must match Zone_Name in NodalReview.json.
ZONES = [
    ("inner-city", "Inner City Node"),
    ("metro", "Metropolitan Node"),
    ("regional", "Regional Node"),
    ("general-urban", "General Urban Zone"),
    ("sub-urban", "Sub-Urban Zone"),
    ("peri-urban", "Peri-Urban Zone"),
    ("led", "LED Zone"),
    ("beyond-udb", "Beyond Urban Development Boundary"),
]


def load(name):
    with open(ROOT / name, encoding="utf-8") as fh:
        return json.load(fh)


def polygons(geometry):
    if geometry["type"] == "Polygon":
        return [geometry["coordinates"]]
    if geometry["type"] == "MultiPolygon":
        return geometry["coordinates"]
    raise ValueError(f"Unsupported geometry {geometry['type']}")


def ring_area(pts):
    a = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        a += x1 * y2 - x2 * y1
    return a / 2


def simplify(pts, tol):
    """Douglas-Peucker on a closed ring (list of (x, y))."""
    if len(pts) < 5:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    # Split the ring at its farthest point from the start so both halves are open lines.
    x0, y0 = pts[0]
    far = max(range(len(pts)), key=lambda i: (pts[i][0] - x0) ** 2 + (pts[i][1] - y0) ** 2)
    keep[far] = True
    stack = [(0, far), (far, len(pts) - 1)]
    tol2 = tol * tol
    while stack:
        a, b = stack.pop()
        if b <= a + 1:
            continue
        ax, ay = pts[a]
        bx, by = pts[b]
        dx, dy = bx - ax, by - ay
        seg2 = dx * dx + dy * dy
        best, best_d = -1, -1.0
        for i in range(a + 1, b):
            px, py = pts[i]
            if seg2 == 0:
                d = (px - ax) ** 2 + (py - ay) ** 2
            else:
                t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / seg2))
                d = (px - ax - t * dx) ** 2 + (py - ay - t * dy) ** 2
            if d > best_d:
                best, best_d = i, d
        if best_d > tol2:
            keep[best] = True
            stack.append((a, best))
            stack.append((best, b))
    return [p for p, k in zip(pts, keep) if k]


def main():
    regions = load("Regions.json")
    zones = load("NodalReview.json")

    lons, lats = [], []
    for fc in (regions, zones):
        for f in fc["features"]:
            for poly in polygons(f["geometry"]):
                for ring in poly:
                    for lon, lat in ring:
                        lons.append(lon)
                        lats.append(lat)
    min_lon, max_lon, min_lat, max_lat = min(lons), max(lons), min(lats), max(lats)
    lat0 = (min_lat + max_lat) / 2
    kx = math.cos(math.radians(lat0))

    scale = (CANVAS_W - 2 * PAD) / ((max_lon - min_lon) * kx)
    canvas_h = round((max_lat - min_lat) * scale + 2 * PAD, 1)

    def proj(lon, lat):
        return (PAD + (lon - min_lon) * kx * scale, PAD + (max_lat - lat) * scale)

    def to_path(geometry):
        parts = []
        for poly in polygons(geometry):
            for ring in poly:
                pts = [proj(lon, lat) for lon, lat in ring]
                if pts[0] == pts[-1]:
                    pts = pts[:-1]
                if abs(ring_area(pts)) < MIN_RING_AREA:
                    continue
                pts = simplify(pts, TOLERANCE)
                if len(pts) < 3:
                    continue
                coords = " ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
                parts.append(f"M{coords}Z")
        return "".join(parts)

    # ---- Raster overlay in metres (local equirectangular) ----
    m_per_deg_lat = 110574.0
    m_per_deg_lon = 111320.0 * kx
    width_m = (max_lon - min_lon) * m_per_deg_lon
    height_m = (max_lat - min_lat) * m_per_deg_lat
    ncols = int(math.ceil(width_m / CELL_M))
    nrows = int(math.ceil(height_m / CELL_M))
    cell_km2 = (CELL_M * CELL_M) / 1e6
    col_x = (np.arange(ncols) + 0.5) * CELL_M

    def mask(geometry):
        edges = []
        for poly in polygons(geometry):
            for ring in poly:
                xs = (np.array([p[0] for p in ring]) - min_lon) * m_per_deg_lon
                ys = (max_lat - np.array([p[1] for p in ring])) * m_per_deg_lat
                edges.append(np.stack([xs[:-1], ys[:-1], xs[1:], ys[1:]], axis=1))
        e = np.concatenate(edges)
        x1, y1, x2, y2 = e.T
        out = np.zeros((nrows, ncols), dtype=bool)
        ymin = np.minimum(y1, y2)
        ymax = np.maximum(y1, y2)
        r0 = np.clip(np.floor(ymin.min() / CELL_M).astype(int), 0, nrows - 1)
        r1 = np.clip(np.ceil(ymax.max() / CELL_M).astype(int), 0, nrows - 1)
        for r in range(r0, r1 + 1):
            yc = (r + 0.5) * CELL_M
            hit = (y1 <= yc) != (y2 <= yc)
            if not hit.any():
                continue
            xs = x1[hit] + (yc - y1[hit]) * (x2[hit] - x1[hit]) / (y2[hit] - y1[hit])
            xs.sort()
            row = np.zeros(ncols + 1, dtype=np.int32)
            for a, b in zip(xs[0::2], xs[1::2]):
                c0 = int(math.ceil(a / CELL_M - 0.5))
                c1 = int(math.floor(b / CELL_M - 0.5))
                c0, c1 = max(c0, 0), min(c1, ncols - 1)
                if c1 >= c0:
                    row[c0] += 1
                    row[c1 + 1] -= 1
            out[r] = np.cumsum(row[:-1]) > 0
        return out

    def label_point(m):
        """Deepest interior cell of a mask, by repeated erosion, in canvas units."""
        cur = m.copy()
        last = cur
        while cur.any():
            last = cur
            nxt = cur.copy()
            nxt[1:, :] &= cur[:-1, :]
            nxt[:-1, :] &= cur[1:, :]
            nxt[:, 1:] &= cur[:, :-1]
            nxt[:, :-1] &= cur[:, 1:]
            cur = nxt
        rows, cols = np.nonzero(last)
        r = rows.mean()
        c = cols.mean()
        # Snap to the nearest cell that is actually inside.
        i = np.argmin((rows - r) ** 2 + (cols - c) ** 2)
        x_m, y_m = col_x[cols[i]], (rows[i] + 0.5) * CELL_M
        lon = min_lon + x_m / m_per_deg_lon
        lat = max_lat - y_m / m_per_deg_lat
        x, y = proj(lon, lat)
        return [round(x, 1), round(y, 1)]

    zone_by_name = {f["properties"]["Zone_Name"]: f for f in zones["features"]}
    missing = [name for _, name in ZONES if name not in zone_by_name]
    if missing:
        raise SystemExit(f"Zones missing from NodalReview.json: {missing}")

    zone_out, zone_masks = [], {}
    for key, name in ZONES:
        f = zone_by_name[name]
        zone_masks[key] = mask(f["geometry"])
        zone_out.append({
            "key": key,
            "name": name,
            "areaKm2": f["properties"]["Area_km2"],
            "d": to_path(f["geometry"]),
        })

    region_out = []
    for f in sorted(regions["features"], key=lambda f: f["properties"]["REGION_ID"]):
        p = f["properties"]
        m = mask(f["geometry"])
        raster_area = m.sum() * cell_km2
        shares = {}
        for key, _ in ZONES:
            shares[key] = round(float(100 * (m & zone_masks[key]).sum() * cell_km2 / raster_area), 1)
        region_out.append({
            "id": p["REGION_ID"],
            "name": p["REGION_NAM"],
            "areaKm2": p["Area"],
            "gdpShare": p["perofGDP"],
            "rasterAreaKm2": round(float(raster_area), 2),
            "zoneShares": shares,
            "label": label_point(m),
            "d": to_path(f["geometry"]),
        })

    data = {
        "viewBox": [0, 0, CANVAS_W, canvas_h],
        "regions": region_out,
        "zones": zone_out,
        "overlayCellM": CELL_M,
    }

    template = (HERE / "template.html").read_text(encoding="utf-8")
    marker = "/*__STORY_DATA__*/null"
    if marker not in template:
        raise SystemExit("template.html is missing the data marker")
    blob = json.dumps(data, separators=(",", ":"), ensure_ascii=False)
    page = template.replace(marker, blob)
    head = (
        "<!doctype html>\n<html lang=\"en\">\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n"
    )
    (HERE / "index.html").write_text(head + page, encoding="utf-8")

    # Report so the numbers quoted in the story can be checked.
    print(f"canvas {CANVAS_W} x {canvas_h}, raster {ncols} x {nrows} at {CELL_M} m")
    print(f"data blob {len(blob) / 1024:.0f} KB")
    for r in region_out:
        print(f"{r['name']}: attr {r['areaKm2']} km2, raster {r['rasterAreaKm2']} km2, GDP {r['gdpShare']}%")
        print("   ", {k: v for k, v in r["zoneShares"].items()}, "sum", round(sum(r["zoneShares"].values()), 1))
    for z in zone_out:
        print(f"{z['name']}: {z['areaKm2']} km2, raster {zone_masks[z['key']].sum() * cell_km2:.2f}")


if __name__ == "__main__":
    main()
