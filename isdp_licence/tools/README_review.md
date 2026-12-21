# ISDP review script

`isdp_review.py` runs the automatic checks in Part B of the ISDP publishing standard. It is signed out and read-only (GET requests only, no sign-in). It reads record counts, never attribute values.

Run from this folder (ArcGIS Pro's Python or any Python 3.9+, no extra packages):

```
python -B isdp_review.py --weekly --exceptions exceptions.csv
python -B isdp_review.py --since 2026-12-21 --exceptions exceptions.csv
```

- `--weekly`: B4 public editing, B5 survey layers, B6 private items inside public maps and apps. About 4 minutes.
- Quarterly (no flag): all automatic checks, about 6 minutes. Set `--since` to the date of the last review, so B2 lists only new items.
- `--stale-years 3`: B9 lists data dates this old or older, for custodians to confirm.
- Output: a folder `review_<date>` with `summary.md` and one CSV per check that flagged something.

`exceptions.csv` is the exceptions register (Part D of the standard): `item_id` (or its first 8 characters, or an owner name for B1/A1), `rule`, `note`. Listed items are skipped for that rule only. Add a row only for a decision the portal manager has made.

Notes:
- B6 "not on ISDP" (400) is information only: another portal's item, such as an ArcGIS Online basemap, or a deleted item. Private items (403) are the real B6 flag.
- B8 from a network that blocks a host (e.g. a cloud session) reports that host's services as broken. Run it from the City network.
- B10 (open decisions) and B11 (access gaps: organisation-only City items that could be public) are not automatic.
