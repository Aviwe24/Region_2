# ISDP licence and downloads work

Folder for the Claude Code jobs on the ISDP portal (isdp.joburg.org.za/portal).
Prepared 16 December 2026.

## Set up (once)

1. On your PC, create the folder `%USERPROFILE%\LocalWork\isdp_licence`.
2. Put every file from this folder into it.
3. Open Claude Code (or Claude Desktop with Claude Code) in that folder.

## Files

| File | What it is |
|---|---|
| `01_prompt_turn_off_public_editing.md` | Job 1: turn off public editing on 26 layers. Run this first. |
| `public_editable_layers_2026-12-16.csv` | The 26 public layers that anyone can edit or delete, checked 16 December 2026. Used by job 1. |
| `02_prompt_turn_off_cgis_downloads.md` | Job 2: turn off downloads on CGIS items. Run after job 1. |
| `ISDP_licence_groups_2026-12-16.xlsx` | Every public item sorted into the four licence groups. Used by job 2. |

## Order

1. Job 1: turn off public editing (urgent).
2. Check the Gauteng GIS portal terms for the hosted Gauteng layers (rivers, wetlands, EMF zones).
3. Job 2: turn off downloads on CGIS items.

Each job does a dry run first, then 10 items, then waits for you before doing the rest, and keeps a backup so it can be undone.
Never type your password into the chat; the script asks for it when it runs.
