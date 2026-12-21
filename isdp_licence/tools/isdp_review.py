"""ISDP review: signed-out, read-only checks from the ISDP publishing standard (Part B).

Usage:
  python -B isdp_review.py                   quarterly review (all automatic checks)
  python -B isdp_review.py --weekly          weekly checks only (B4, B5, B6)
  python -B isdp_review.py --since 2026-12-21   B2: items created on or after this date
  python -B isdp_review.py --stale-years 3      B9: flag data dates older than this (default 3)
  python -B isdp_review.py --exceptions exceptions.csv  skip listed items for listed rules
  python -B isdp_review.py --out <folder>       where to write the report (default ./review_<date>)

Safety:
  - Sends GET requests only, with no sign-in and no token. It changes nothing.
  - Never reads or writes attribute values: record counts only.
  - B10 (open decisions) and B11 (access gaps) need a person or a signed-in run; the report says so.

exceptions.csv columns: item_id,rule   (rule like A11 or B1; item_id may be the first 8 characters)
"""
import argparse, csv, datetime as dt, json, os, re, sys, time
import urllib.parse, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

PORTAL = "https://isdp.joburg.org.za/portal"
REST = PORTAL + "/sharing/rest"
CATALOG = "b7b51892bd154459b10a97d8ff475a37"   # ISDP Data Site Content (org-only catalog group)
DATAHUB = "b9157ba7ef2e4a318e8d2b3d68749078"   # Data Hub (public)
PUBLISHER = "isdp_publisher"
EXPECTED_OWNERS = {PUBLISHER, "esri_apps", "esri_webstyles"}
COPY_TYPES = {"CSV", "Shapefile", "File Geodatabase", "GeoJson", "KML", "Microsoft Excel"}
MAP_TYPES = {"Web Map", "Web Scene"}
APP_TYPES = {"Web Mapping Application", "Web Experience", "Dashboard", "StoryMap",
             "Hub Page", "Site Page", "Hub Site Application", "Site Application"}
OLD_TERMS = "may not be redistributed"
FIRST_LINE = re.compile(r"^\s*(Data date|Published):", re.I)


# ---------- HTTP (GET only) ----------
def get(url, timeout=60, **params):
    params.setdefault("f", "json")
    full = url + "?" + urllib.parse.urlencode(params)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(full, headers={"User-Agent": "isdp-review"}),
                                        timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            return {"_http": e.code}
        except Exception as e:  # timeouts, resets
            if attempt == 2:
                return {"_neterr": type(e).__name__}
            time.sleep(2 * (attempt + 1))


def err_code(d):
    if "_http" in d:
        return str(d["_http"])
    if "_neterr" in d:
        return d["_neterr"]
    if "error" in d:
        return str(d["error"].get("code", "error"))
    return None


def text(html):
    return re.sub(r"<[^>]+>", " ", html or "").replace("&nbsp;", " ").strip()


# ---------- data ----------
def search_all(q, **extra):
    out, start = [], 1
    while start and start > 0:
        d = get(REST + "/search", q=q, num=100, start=start, **extra)
        if err_code(d):
            sys.exit(f"Search failed ({err_code(d)}): {q}")
        out += d.get("results", [])
        start = d.get("nextStart", -1)
    return out


def org_id():
    d = get(REST + "/portals/self")
    return d.get("id")


class Exceptions:
    def __init__(self, path):
        self.rows = []
        if path:
            with open(path, newline="", encoding="utf-8-sig") as f:
                for r in csv.DictReader(f):
                    self.rows.append((r["item_id"].strip().lower(), r["rule"].strip().upper()))

    def skip(self, item_id, rule):
        # item_id may also be an owner name (for B1/A1)
        return any(item_id.lower().startswith(i) and rule == r for i, r in self.rows)


# ---------- checks ----------
def b1_counts(items, exc):
    by_owner = {}
    for it in items:
        by_owner[it["owner"]] = by_owner.get(it["owner"], 0) + 1
    flags = [{"owner": o, "public_items": n} for o, n in sorted(by_owner.items(), key=lambda x: -x[1])
             if o not in EXPECTED_OWNERS and not exc.skip(o, "B1")]
    return by_owner, flags


def b2_new(items, since, cat_ids, exc):
    rows = []
    for it in items:
        if it["created"] < since or it["owner"] in ("esri_apps", "esri_webstyles"):
            continue
        problems = []
        if it["owner"] != PUBLISHER and not exc.skip(it["id"], "A1") and not exc.skip(it["owner"], "A1"):
            problems.append("A1 owner")
        if it["type"] not in COPY_TYPES and it["id"] not in cat_ids and not exc.skip(it["id"], "A2"):
            problems.append("A2 not in catalog")
        if not FIRST_LINE.match(text(it.get("description"))):
            problems.append("A4 no first line")
        if not (it.get("accessInformation") or "").strip():
            problems.append("A5 no credits")
        if not text(it.get("licenseInfo")):
            problems.append("A6 no terms")
        if not it.get("thumbnail"):
            problems.append("A7 no picture")
        if not it.get("categories"):
            problems.append("A7 no topic")
        rows.append({"id": it["id"], "title": it["title"], "type": it["type"], "owner": it["owner"],
                     "created": dt.datetime.fromtimestamp(it["created"] / 1000).date().isoformat(),
                     "problems": "; ".join(problems) or "OK"})
    return rows


def b3_catalog_gaps(datahub_items, cat_ids, exc):
    return [{"id": it["id"], "title": it["title"], "type": it["type"]}
            for it in datahub_items
            if it["id"] not in cat_ids and it["type"] not in COPY_TYPES and not exc.skip(it["id"], "B3")]


def service_info(it):
    url = it.get("url") or ""
    if "/FeatureServer" not in url and "/MapServer" not in url:
        return it, None
    base = re.split(r"(/FeatureServer|/MapServer)", url)
    base = base[0] + base[1]
    return it, get(base, timeout=45)


SURVEY_LAYERS = set()


def find_survey_layers(items):
    """Feature services linked from public Survey123 forms (Survey2Service = what the form
    submits to; Survey2Data = its data, usually the parent)."""
    forms = [it for it in items if it["type"] == "Form"]

    def rel(f):
        ids = set()
        for rt in ("Survey2Service", "Survey2Data"):
            d = get(REST + f"/content/items/{f['id']}/relatedItems", relationshipType=rt, direction="forward")
            ids |= {r["id"] for r in d.get("relatedItems", []) if r.get("type") == "Feature Service"}
        return ids

    with ThreadPoolExecutor(8) as ex:
        for ids in ex.map(rel, forms):
            SURVEY_LAYERS.update(ids)
    return len(forms)


def b4_b5_b8(items, exc, need_b8=True):
    n_forms = find_survey_layers(items)
    print(f"  {n_forms} public forms, {len(SURVEY_LAYERS)} linked public survey layers")
    svc_items = [it for it in items if it.get("url")]
    with ThreadPoolExecutor(8) as ex:
        results = list(ex.map(service_info, svc_items))
    b4, b5, b8 = [], [], []
    for it, s in results:
        if s is None:
            continue
        code = err_code(s)
        host = urllib.parse.urlparse(it["url"]).hostname or ""
        if code:
            if need_b8 and not exc.skip(it["id"], "B8"):
                b8.append({"id": it["id"], "title": it["title"], "host": host, "error": code,
                           "owner_to_tell": "ISDP" if host.startswith("isdp.") else host})
            continue
        caps = (s.get("capabilities") or "").lower()
        eti = s.get("editorTrackingInfo") or {}
        obac = eti.get("enableOwnershipAccessControl")
        anon_upd = eti.get("allowAnonymousToUpdate", True) if obac else True
        anon_del = eti.get("allowAnonymousToDelete", True) if obac else True
        if ("update" in caps and anon_upd) or ("delete" in caps and anon_del):
            if not exc.skip(it["id"], "B4"):
                b4.append({"id": it["id"], "title": it["title"], "capabilities": s.get("capabilities"),
                           "owner_only_access": bool(obac)})
        if it["id"] in SURVEY_LAYERS:
            parent = not s.get("isView")
            anon_q = eti.get("allowAnonymousToQuery", True) if obac else True
            readable = "query" in caps and anon_q
            if (parent or readable) and not exc.skip(it["id"], "B5"):
                n = None
                if readable:
                    c = get(it["url"].split("/FeatureServer")[0] + "/FeatureServer/0/query",
                            where="1=1", returnCountOnly="true")
                    n = c.get("count")
                b5.append({"id": it["id"], "title": it["title"], "is_parent": parent,
                           "public_can_query": readable, "records_visible_signed_out": n})
    return b4, b5, b8


_access_cache = {}


def item_access(iid):
    if iid not in _access_cache:
        d = get(REST + f"/content/items/{iid}", timeout=45)
        _access_cache[iid] = d.get("access") or err_code(d) or "unknown"
    return _access_cache[iid]


ITEMID_RE = re.compile(r'"(?:itemId|itemid|portalItemId)"\s*:\s*"([0-9a-f]{32})"')


def b6_private_inside(items, exc):
    """403 = private (visitors get a sign-in prompt). 400 = not on ISDP: another portal's item
    (e.g. an ArcGIS Online basemap) or a deleted one; reported apart, for a person to look at."""
    rows, missing = [], []
    hosts = [it for it in items if it["type"] in MAP_TYPES | APP_TYPES]

    def scan(it):
        d = get(REST + f"/content/items/{it['id']}/data", timeout=60)
        if err_code(d):
            return it, []
        ids = set(ITEMID_RE.findall(json.dumps(d))) - {it["id"]}
        return it, sorted(ids)

    with ThreadPoolExecutor(8) as ex:
        scanned = list(ex.map(scan, hosts))
    all_ids = sorted({i for _, ids in scanned for i in ids})
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(item_access, all_ids))
    for it, ids in scanned:
        for i in ids:
            acc = _access_cache.get(i)
            if acc == "public" or exc.skip(it["id"], "B6"):
                continue
            row = {"public_item": it["id"], "title": it["title"], "type": it["type"],
                   "uses_item": i, "that_item_signed_out": acc}
            (missing if acc == "400" else rows).append(row)
    return rows, missing, len(hosts)


def b7_fields(items, exc):
    rows = []
    for it in items:
        if it["owner"] != PUBLISHER:
            continue
        desc, terms = text(it.get("description")), text(it.get("licenseInfo"))
        p = []
        if not FIRST_LINE.match(desc):
            p.append("no first line")
        if "to be confirmed" in desc.lower()[:300]:
            p.append("first line: to be confirmed")
        if not (it.get("accessInformation") or "").strip():
            p.append("no credits")
        if not terms:
            p.append("no terms")
        if OLD_TERMS in terms.lower() and "city of johannesburg" in terms.lower() and "cgis" not in terms.lower():
            p.append("old 'may not be redistributed' text")
        if p and not exc.skip(it["id"], "B7"):
            rows.append({"id": it["id"], "title": it["title"], "type": it["type"], "problems": "; ".join(p)})
    return rows


MONTHS = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july",
                                      "august", "september", "october", "november", "december"], 1)}


def b9_dates(items, stale_years):
    rows, now = [], dt.date.today()
    for it in items:
        if it["owner"] != PUBLISHER or it["type"] in COPY_TYPES:
            continue
        m = re.match(r"^\s*Data date:\s*([^.]*)\.\s*Custodian:\s*([^.]*)\.\s*Updated:\s*([^.]*)",
                     text(it.get("description")), re.I)
        if not m:
            continue
        date_s, cust, freq = (x.strip() for x in m.groups())
        if "live" in date_s.lower() or "once-off" in freq.lower():
            continue
        y = re.search(r"(19|20)\d{2}", date_s)
        if not y:
            continue
        mon = next((v for k, v in MONTHS.items() if k in date_s.lower()), 1)
        age = (now - dt.date(int(y.group()), mon, 1)).days / 365.25
        if age >= stale_years:
            rows.append({"id": it["id"], "title": it["title"], "custodian": cust,
                         "data_date": date_s, "updated": freq, "age_years": round(age, 1)})
    return sorted(rows, key=lambda r: (r["custodian"], -r["age_years"]))


# ---------- report ----------
def write_csv(folder, name, rows):
    if not rows:
        return
    with open(os.path.join(folder, name), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--weekly", action="store_true")
    ap.add_argument("--since", default=None, help="YYYY-MM-DD for B2 (default: 92 days ago)")
    ap.add_argument("--stale-years", type=float, default=3)
    ap.add_argument("--exceptions", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()

    today = dt.date.today().isoformat()
    out = a.out or f"review_{today}{'_weekly' if a.weekly else ''}"
    os.makedirs(out, exist_ok=True)
    exc = Exceptions(a.exceptions)
    oid = org_id()
    if not oid:
        sys.exit("Could not read portals/self.")
    print("Reading public items (signed out)...")
    items = search_all(f"orgid:{oid}")
    total = len(items)
    lines = [f"# ISDP {'weekly' if a.weekly else 'quarterly'} review, {today}", "",
             "Signed out, read-only. Record counts only; no attribute values were read.", "",
             f"Public items: {total}", ""]
    summary = []

    print("B4, B5" + ("" if a.weekly else ", B8") + ": services...")
    b4, b5, b8 = b4_b5_b8(items, exc, need_b8=not a.weekly)
    print("B6: maps and apps...")
    b6, b6_missing, n_hosts = b6_private_inside(items, exc)
    write_csv(out, "b6_not_on_isdp.csv", b6_missing)
    summary += [("B4 public editing", len(b4), "b4_public_editing.csv"),
                ("B5 survey layers public or readable", len(b5), "b5_survey_layers.csv"),
                (f"B6 private items inside public maps/apps ({n_hosts} scanned)", len(b6), "b6_private_inside.csv"),
                ("B6 (info) references to items not on ISDP: other portals' or deleted", len(b6_missing), "b6_not_on_isdp.csv")]
    write_csv(out, "b4_public_editing.csv", b4)
    write_csv(out, "b5_survey_layers.csv", b5)
    write_csv(out, "b6_private_inside.csv", b6)

    if not a.weekly:
        print("B1, B2, B3, B7, B9...")
        cat_ids = {it["id"] for it in search_all(f"orgid:{oid}", filter=f"group:{CATALOG}")}
        datahub = search_all(f"orgid:{oid}", filter=f"group:{DATAHUB}")
        by_owner, b1 = b1_counts(items, exc)
        since = a.since or (dt.date.today() - dt.timedelta(days=92)).isoformat()
        since_ms = int(dt.datetime.fromisoformat(since).timestamp() * 1000)
        b2 = b2_new(items, since_ms, cat_ids, exc)
        b3 = b3_catalog_gaps(datahub, cat_ids, exc)
        b7 = b7_fields(items, exc)
        b9 = b9_dates(items, a.stale_years)
        lines += ["Public items by owner:", ""] + [f"- {o}: {n}" for o, n in sorted(by_owner.items(), key=lambda x: -x[1])] + [""]
        lines += [f"Items in Data Hub search (catalog group): {len(cat_ids)}", ""]
        b2_bad = [r for r in b2 if r["problems"] != "OK"]
        summary = [("B1 unexpected owners of public items", len(b1), "b1_owners.csv"),
                   (f"B2 new public items since {since} with problems (of {len(b2)} new)", len(b2_bad), "b2_new_items.csv"),
                   ("B3 in Data Hub but not in the catalog", len(b3), "b3_catalog_gaps.csv")] + summary + [
                   ("B7 description line, credits or terms missing or old", len(b7), "b7_fields.csv"),
                   ("B8 services that don't answer", len(b8), "b8_broken.csv"),
                   (f"B9 data dates {a.stale_years:g}+ years old, for custodians to confirm", len(b9), "b9_dates_to_confirm.csv")]
        for name, rows in [("b1_owners.csv", b1), ("b2_new_items.csv", b2), ("b3_catalog_gaps.csv", b3),
                           ("b7_fields.csv", b7), ("b8_broken.csv", b8), ("b9_dates_to_confirm.csv", b9)]:
            write_csv(out, name, rows)

    lines += ["| Check | Flagged | File |", "|---|---|---|"]
    lines += [f"| {n} | {c} | {f if c else '-'} |" for n, c, f in summary]
    if not a.weekly:
        lines += ["", "Not automatic:",
                  "- B10 open decisions: compare with the last review's open list.",
                  "- B11 access gaps (organisation-only City items that could be public): needs a signed-in run."]
    with open(os.path.join(out, "summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"\nReport folder: {os.path.abspath(out)}")


if __name__ == "__main__":
    main()
