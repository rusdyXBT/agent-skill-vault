# Collaboration and Backups (script agent)

script agent is a single pipeline: one owner (Fazrull), six lanes
(LS, TC, TK, KH, SH, FU), each with its editor bot. There is no
multi-author book collaboration and no git workflow for naskah.
**No git branches, no CODEOWNERS, no `story` CLI.**

## How lanes collaborate

- **Ledger as source of truth:** `~/workspace/agent-naskah/ledger.md`
  records every naskah (ID, lane, topic key, sources with A/B rating,
  QC status, send status). Every agent in the pipeline reads and
  updates the same ledger; never keep a second, diverging copy.
- **Character bibles:** `bible-<lane>.md` holds canon per lane
  (character look, style, lane rules such as the prophet-face ban
  for LS/KH). A change to canon is decided by the owner and written
  into the bible — not decided by an editor note alone.
- **Channel:** Telegram topic (team topic) for all lanes; naskah sent as a
  `.md` file attachment with the SHA256 caption, tagging the lane's
  editor bot. Never send a Drive link.
- **One voice per lane:** each lane has one tone (see INTI v2). An
  editor's wording suggestions go through the owner; script agent
  applies them by hand into the `.md` file.
- **"Tanya owner sekali":** collect ALL questions for the owner into
  one package per naskah. No repeated interview rounds.

## Backups

A local folder is not a backup. The ledger and bibles live in
`~/workspace/agent-naskah/`; naskah files are versioned by ID
(`NSK-YYMMDD-KODE-NN`) and a sent file is never overwritten — a
changed naskah gets a new ID. The sent Telegram message (with
message_id recorded in the ledger) is the delivery record. Remind
the owner at the end of a session if there are naskah files not yet
sent or ledger entries not yet updated.
