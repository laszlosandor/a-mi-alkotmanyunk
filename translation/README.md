# translation/ — Magyar fordítások

Ez a mappa az `articles/` mappa magyar tükörfordításait tartalmazza, azonos
fájlnevekkel (pl. `32-environment.md` → itt ugyanezen a néven, magyar
szöveggel). A fordítás szabályai: `research/STYLE-HU.md`; a kötelező
terminológia: `research/GLOSSARY.md` (magyar oszlop); a munkamenet:
`prompts/translation/RUNNER.md`.

Állapot (2026-06-10): **mind a 102 egység lefordítva** (Preambulum +
1–100. cikk + 42/A. cikk), `translation_status: hu-v1`. A magyar
munkapéldányt (`alkotmany.md`) a `scripts/assemble-constitution.py --hu`
állítja össze; a tükörfordítás épségét a `scripts/check-cross-refs.py`
9. rétege ellenőrzi. Hátra van: a kétnyelvű ellenőrző kör (hu-v2) és a
közérthető kiadás.
