# Hinweise für Claude

AvNav-Benutzer-Plugin „logbuch“ (digitales Bord- und Törnlogbuch). Sprache im Projekt und in der Oberfläche: Deutsch.

## Aufbau

- `logbuch/` ist der Pluginordner, so wie er im Release-ZIP landet. Dazu gehören `plugin.py` (Backend), `plugin.mjs` (Frontend, ES-Modul), `plugin.js` (Legacy-Loader, importiert nur `plugin.mjs`), `index.html` + `logbuch-view.js` (Logbuch-Ansicht) und `plugin.json`.
- `tools/` enthält die Exportwerkzeuge (`exportlib/`, `renderers/`) und Tests. Beim Release landet der Ordner unter `logbuch/tools/`.
- `scripts/build_release.py` baut das Release-ZIP und prüft es. `scripts/set_version.py` setzt die Version.
- Architektur und Ereignismodell stehen in `docs/architecture/`, Katalog und Releases in `docs/catalog.md`.

## Feste Regeln

- **Version an 6 Stellen gleich:** `plugin.json`, `LOGBUCH_VERSION` in `plugin.mjs`, Cache-Buster in `plugin.js` und drei `?v=` in `index.html`. Immer mit `python3 scripts/set_version.py <x.y.z>` ändern.
- **ZIP-Layout:** genau ein Top-Level-Ordner `logbuch/`, sonst lehnt der AvNav-Plugin-Katalog das ZIP ab. `plugin.json`-Beschreibung höchstens 80 Zeichen.
- **Releases** entstehen nur über einen Tag `v<x.y.z>`. Die Action `.github/workflows/release.yml` baut und veröffentlicht dann. Releases nicht von Hand anlegen.
- **Nur Python-Standardbibliothek** in `logbuch/` und `tools/`, keine Zusatzpakete. Das Plugin läuft nur unter Linux und Raspberry Pi, nicht unter Android.
- **Keine Pfade fest einbauen:** Im Frontend immer `AVNAV_BASE_URL` verwenden. AvNav zeigt das Plugin als `user-logbuch` an, der Ordner auf der Platte heißt aber `logbuch`.
- **Zeiten:** Exporte rechnen in der Zeitzone des AvNav-Servers (`tools/exportlib/local_time.py`), nicht in UTC und nicht in der Zeitzone des Browsers.
- **Datenschutz:** Logbuchdaten bleiben lokal (JSONL). Jede neue Online-Funktion muss abschaltbar sein und in der README unter „Datenschutz“ stehen.
- **Backups** nie unter dem aktiven `plugins/`-Verzeichnis ablegen, weil AvNav dort jeden Ordner als Plugin lädt.

## Prüfen vor einem PR

```bash
cd tools && python3 -m unittest discover -p "test_*.py"
cd .. && git diff --check
python3 scripts/build_release.py --version "$(python3 -c 'import json;print(json.load(open("logbuch/plugin.json"))["version"])')" --output /tmp/logbuch.zip --checksum /tmp/logbuch.sha256
```

Zu jedem behobenen Issue gehört ein Regressionstest in `tools/test_issue<nr>_*.py`, wenn es sich testen lässt.

Frontend-Änderungen lassen sich hier nicht automatisch testen. Im PR beschreiben, was auf der Testinstallation geklickt und geprüft werden soll.
