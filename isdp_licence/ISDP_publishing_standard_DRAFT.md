# ISDP publishing standard and quarterly review

Draft 1, 21 December 2026. For review. Not yet approved.

## Purpose

ISDP's goal is to make City data as open and easy to use as possible, and to keep it trustworthy.
This standard sets out:
- what every public item needs before it goes out (Part A);
- how the portal is checked afterwards (Part B);
- who does what (Part C).

It applies to new public items, and to existing items when they change.

## Part A: Publishing standard

### How an item goes public

1. Staff publish under their own account and share with the organisation only.
2. They ask the ISDP portal team to make it public.
3. The team checks the item against rules A1 to A14 below.
4. The team transfers ownership to `isdp_publisher` and shares it publicly.

Only the ISDP portal team's role can share to the public. Other roles can't. Nobody signs in as `isdp_publisher`; items are transferred to it. Each item's history then shows who published it.

If a rule can't be met yet, the item still goes public. It is marked "to be confirmed" and the review follows up. Missing details never keep City data off the portal.

### Rules

| # | Rule | Why |
|---|---|---|
| A1 | **Owner:** `isdp_publisher`. Exceptions are listed in the exceptions register (Part D). | Pages show "City of Johannesburg \| ISDP", not a staff name. |
| A2 | **Sharing:** public, plus the "Data Hub" group and the catalog group "ISDP Data Site Content". CSV and shapefile download copies don't go in the catalog. | Without the catalog group, the Data Hub page says "This page may have been moved or deleted". |
| A3 | **Title:** plain words, no "copy", "_v2", underscores or file names. Old plans: "(superseded by …)". Drafts and earlier issues: "(draft, <month year>)" or "(earlier issue, <month year>)". | People find the right item and know its status. |
| A4 | **First line of the description:** "Data date: <month year>. Custodian: <department>. Updated: <frequency>." For documents: "Published: <month year>. Custodian: <department>. Updated: once-off." If unknown: "to be confirmed". | Users can see how current the data is and who looks after it. |
| A5 | **Credits:** "City of Johannesburg, <department>", or the outside source's own credit. | Correct attribution. |
| A6 | **Terms of use:** the set text for the item's source: City own data (CC BY 4.0), CGIS base data, or the named outside source. Paid consultant work: CC BY, "Prepared by <consultant> for the City of Johannesburg". Developer-paid plans: "© <developer>", reuse needs their permission. | Users know if and how they may reuse it. |
| A7 | **Picture and topic:** a thumbnail and one topic category. | The item shows well in search and "Browse by topic". |
| A8 | **Editing and downloads:** public editing off. Downloads follow the licence: on for open data, off where the owner's terms say view only. | Nobody outside can change or delete City data. |
| A9 | **Maps and apps:** no private layers inside a public map or app. | A private layer makes every visitor sign in. |
| A10 | **Surveys:** the survey's main (parent) layer stays organisation only. The public uses a view that can only add entries. Never tick "share results with everyone" in Survey123. To show comments publicly, make a separate read-only view with chosen fields and approved comments only. | Respondents' names and contact details stay private. |
| A11 | **Personal information:** no names, phone numbers, email addresses or ID numbers in public data, unless the person agreed or it is listed in the exceptions register. Check house-level addresses linked to events or people. | POPIA (Protection of Personal Information Act). |
| A12 | **Duplicates and old versions:** before hiding anything, scan the public maps, apps and pages that use it, and repoint them first. Hide only true duplicates. Keep old versions public with a label (A3) and a link to the current one. Nothing is deleted without approval. | Hiding can break maps; old plans are still useful. |
| A13 | **Check signed out before announcing:** open the public Data Hub page or app in a fresh, signed-out browser window. Check it opens, the map draws, pop-ups work and there's no sign-in prompt. Don't rely on Map Viewer (it asks public visitors to sign in) or on a tab already open (it may be cached). | Users see what we see. |
| A14 | **When data changes:** update the first-line date, and the terms or credits if the source changed. | The date stays true. |

### Next level (aim for these; not required yet)

| # | Rule |
|---|---|
| N1 | Field descriptions (a data dictionary) for each data layer. |
| N2 | A contact mailbox for each dataset. |
| N3 | The API (service) link shown on the dataset page. |
| N4 | Usage figures published each quarter (views, downloads). |

## Part B: Review

Checks B1 to B11 run as one signed-out, read-only script. The results go into a short report.

### Every week (automatic)

| # | Check | Flag when |
|---|---|---|
| B4 | Public editing | A public layer lets anyone update or delete records, without owner-only access. |
| B5 | Survey main layers | A survey's parent layer is public, or lets anyone read records. |
| B6 | Private layers in public maps and apps | Any are found. |

### Every quarter

| # | Check | Flag when |
|---|---|---|
| B1 | Counts: public total and by owner (Esri's own system items counted apart) | A staff account owns public items not in the register. |
| B2 | New public items since the last review | An item fails A1 to A11. |
| B3 | Catalog gaps | An item is in "Data Hub" but not in the catalog group. |
| B7 | Description line, credits, terms | Missing, "to be confirmed", or the old "may not be redistributed" text on City own data. |
| B8 | Broken services and links | A service doesn't answer or a page doesn't open. Outside services (CGIS, Gauteng) are reported to their owners. |
| B9 | Data dates to confirm | A list for custodians to confirm. ISDP layers don't record last-edit dates, so this can't be automatic. |
| B10 | Open decisions | Items still waiting since the last review. |
| B11 | Access gaps | City items shared with the organisation only that could be public. |

Items on the exceptions register (Part D) are skipped for the rule they're listed against.

## Part C: Roles and rhythm (to be decided)

| Role | Who | Does what |
|---|---|---|
| Approves a new public item | [to decide] | Signs off rules A1 to A14 |
| ISDP portal team | [to decide] | Publishes, runs the review, keeps the register |
| Custodians | Each department | Confirm data dates, custodian and licence; answer review findings |
| Acts on review findings | [to decide] | Owns the list until each finding is closed |

- Review dates: [to decide].
- Report goes to: [to decide].
- Results logged in: [to decide].

## Part D: Exceptions register

Each entry records the item, the rule it doesn't meet, the reason, who decided and the date.

| Item | Rule | Reason | Decided by | Date |
|---|---|---|---|---|
| Valuation Purchases (map service, web map, Full Title and Sectional Title Purchases) | A11 | Kept public, as CGIS publishes the same data | Portal manager | 17 Dec 2026 |
| Disaster Management Incidents | A11 | Public; some records give house-number addresses | Portal manager | 21 Dec 2026 |
| Survey123 forms, their views and survey web maps; Hub sites and pages | A1 | Stay with the form owner's account so the forms keep working | Portal manager | 18 Dec 2026 |
| Esri system items (esri_apps, esri_webstyles) | B1 | Built-in; apps and maps need them | Portal manager | 21 Dec 2026 |
