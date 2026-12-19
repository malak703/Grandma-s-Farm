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
