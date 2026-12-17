<<<<<<< HEAD
# Grandma’s Last Garden · حديقة جدتي الأخيرة

An inherited garden, a biscuit tin of savings, and Grandma Hazel’s letters among the seeds. Restore the garden and help the village, alone or with a friend.

## Run on Windows

Requires Node.js 24 or newer. Open this folder in a terminal:

```powershell
npm install
npm start
```

Open **http://localhost:3310**. Dependencies are already present in this workspace copy, so you can skip installation here. You can also double-click `START_GAME.cmd`.

After changing server or shared game content, stop the running server with Ctrl+C, run `npm start` again, and refresh the browser. `npm run dev` watches server changes. If port 3310 is already occupied, stop the previous instance or use `$env:PORT='3314'; npm start`.

The original `../harvest-hollow` project is separate. This project's saves live in `data/`; browser preferences and player keys use a separate `glg.*` namespace. Do not delete `data/` to refresh the game.

## What changed

- New painted garden intro, bilingual title, cream/olive/terracotta interface, quieter gardener colours, recoloured architecture and selected crops, and a clearer level badge and progress bar.
- Five original English/Arabic letters unlock at farm levels 1, 2, 4, 8 and 12. Open **Grandma’s letters** in the game. Existing quest letters still drive task rewards.
- New farms start with **1,500 coins and 15 acorns**. Crops take **25% of the original growing time**; wheat takes 15 seconds. Waterable crops and sprinklers use the matching 7.5-minute threshold. The visual day/night cycle lasts 30 minutes.
- Six renamed varieties with changed prices and selected visual recolours: Heirloom Wheat, Golden Carrot, Wild Strawberry, Garden Sage, Rosemary and Damask Rose. Internal crop IDs remain compatible with crafting and saves.
- Three restoration tiers each for the well, farmhouse, market stand and benches. The first well upgrade is available at level 2 for 450 coins; the reading porch at level 3 for 900; the market canopy at level 3 for 650; woven bench cushions at level 2 for 250.
- **Friendship** replaces the Journal's ambiguous “Together” tab. It records shared harvests, gifts and milestones; a second player is optional.
- Original synthesized piano/plucked-string title music, alongside the credited acoustic tracks.
- English/Arabic language selection, Arabic numbers and right-to-left layouts. The main interface, market, inventory, notifications, new story and upgrade text have Arabic translations. Many inherited advanced features still fall back to English; this is not yet a complete translation of the original game's thousands of strings.
- AI helper and upstream telemetry are off by default in `server/garden-start.js`. Calendar defaults to `Africa/Cairo`.
- Windows journal recovery closes a failed write descriptor before retrying, preventing a partial-write retry from leaving a corrupt gap.

Starting money changes apply to new farms, not existing balances. Original 3D meshes and some illustrations remain, with new colour treatment; this is a distinct adaptation, not an entirely new asset library.

## Checks

```powershell
npm test
npm run test:browser
```

The default suite covers the fork's content/languages/story/music, farming, upgrades, calendar, persistence, and HTTP startup. The browser check launches an isolated farm on port 3312 and writes screenshots under `artifacts/`; it needs Chrome installed. It does not use your main farm save.

`npm run test:upstream` retains the complete original test suite. Tests that assert the original branding, Bulgarian catalogs, prices and exact timers have not all been ported to this fork.

## Editing

- `shared/content/garden.js`: crop varieties, prices and speed multiplier.
- `shared/content/config.js`: new-farm balances.
- `shared/content/upgrades.js`: restoration costs, unlocks and benefits.
- `public/js/garden-story.js`: bilingual chapter letters.
- `public/js/i18n/ar/`: Arabic catalogs and content names.
- `public/css/garden.css`: interface, intro and RTL layouts.
- `tools/make-garden-music.py`: reproducible original score.

## Credits

Adapted from Krasimir Kralev’s Harvest/Harness Hollow. The original MIT license is retained in `LICENSE`; original documentation is in `docs/upstream-readme.md`. Asset and music credits remain beside their files. The new intro painting was generated for this project; the new score uses synthesized instruments and no sampled recording.
=======
# Grandma-s-Farm
>>>>>>> e1f21ad9217c9486fb75becce92448569fb079f4
