# Job 2: turn off downloads on CGIS items

Run after job 1. Copy everything below the line into Claude Code, in this folder.

---

Turn off public downloads on the CGIS items on the ISDP portal (isdp.joburg.org.za/portal). CGIS's data terms say its cadastral and aerial photography data must not be published on the internet, so until CGIS agrees in writing these items are view-only on ISDP.

Which items: in ISDP_licence_groups_2026-12-16.xlsx, Items tab, every row whose "Final group" is "3. CGIS data (CGIS terms)", plus "AfriGIS Consolidated Suburbs". Read the saved values of the Final group column. If any row's Final group is blank, stop and tell me.

What to do for each kind of item:
1. Hosted feature layers (service address on isdp.joburg.org.za/hosting): switch off export ("Allow others to export to different formats"). Keep the layer public and viewable.
2. Download copy items (Shapefile, CSV, File Geodatabase, GeoJSON, Excel): stop sharing them with the public; keep them shared with the organisation. Do not delete them.
3. Items whose service is on ags.joburg.org.za: these are CGIS's own services. Change nothing on them; just list them for me.
4. Maps, apps and documents: leave as they are.

Rules:
- Use the ArcGIS API for Python. The owners are City (@JOBURG) accounts, which may sign in through City single sign-on, so a username and password may not work. Sign in through the browser, or with ArcGIS Pro's sign-in (GIS("pro")), or ask me for a portal administrator account. Never save or print a password.
- First save a backup CSV of each item's current sharing and export setting, and write a short undo script.
- Check which public site pages, maps or apps link to each download copy item and list them. Don't unshare an item a public page links to without asking me.
- Step 1: dry run. List every item, what you would change, and the pages that link to it. Change nothing.
- Step 2: change 10 items only, then stop and tell me how to check them on the portal and on the Data Hub while signed out.
- Step 3: only after I say go, do the rest, then give me a summary: changed, skipped and why, the list of ags.joburg.org.za items, and where the backup is.

Note: turning off export removes the download button, but a public layer can still be read in full through its service address. This stops casual downloads, not determined ones.
