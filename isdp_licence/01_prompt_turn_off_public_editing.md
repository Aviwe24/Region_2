# Job 1: turn off public editing

Copy everything below the line into Claude Code, in this folder.

---

Some public layers on the ISDP portal (isdp.joburg.org.za/portal) have editing switched on, with update and delete allowed and no ownership control. Anyone on the internet could change or delete their data. Switch off editing on them.

Which layers: the 26 in public_editable_layers_2026-12-16.csv (checked 16 December 2026). Before changing anything, read each service again and confirm it still allows Create, Update or Delete; skip any that no longer do. Do not touch Survey123 form layers that are not in the CSV.

What to change: on each hosted feature layer, set the capabilities to Query only, keeping Extract or Sync if they are on now. That removes Create, Update, Delete, Editing and Uploads. Keep the layer public, and keep its data, symbols and pop-ups unchanged.

Rules:
- Use the ArcGIS API for Python. The owners are City (@JOBURG) accounts, which may sign in through City single sign-on, so a username and password may not work. Sign in through the browser, or with ArcGIS Pro's sign-in (GIS("pro")), or ask me for a portal administrator account. Never save or print a password.
- First save a backup CSV of each layer's current capabilities and editor settings, so every change can be undone, and write a short undo script.
- Find any web map, app or form that edits these layers (for example an editor widget or a field app) and list it. If something depends on editing, stop and ask me about that layer.
- Step 1: dry run. List each layer, its capabilities now, what they will become, and anything that depends on editing. Change nothing.
- Step 2: change 3 layers, then check each one's service page (…/FeatureServer?f=json) shows no Create, Update or Delete. Stop and tell me how to check them.
- Step 3: only after I say go, do the rest, check them the same way, and give me a summary: changed, skipped and why, and where the backup is.
