# AvNav-Plugin-Katalog

Dieses Plugin soll im [AvNav-Plugin-Katalog](https://wellenvogel.github.io/avnav-plugin-catalog/) gelistet werden. Die Anforderungen stehen auf der [Entwicklerseite des Katalogs](https://wellenvogel.github.io/avnav-plugin-catalog/de/developer.html).

## Katalogeintrag

| Feld | Wert |
|---|---|
| name | `logbuch` |
| description (de) | Digitales Logbuch mit Widgets, Törnverwaltung und HTML-/KMZ-Export |
| description (en) | Digital logbook with widgets, trip management and HTML/KMZ export |
| version | aktuelle Version aus `logbuch/plugin.json` |
| platform | `linux`, `raspberry` |
| type | `zip` |
| download_url | `https://github.com/Surfer2010/avnav-logbuch-plugin/releases/download/v$version/avnav-logbuch-plugin-$version.zip` |
| documentation | `https://github.com/Surfer2010/avnav-logbuch-plugin/blob/v$version/README.md` |
| src_url | `https://github.com/Surfer2010/avnav-logbuch-plugin` |
| author | `Surfer2010` |
| license | `GPL-3.0` |
| update | `github` |
| filename | `avnav-logbuch-plugin-$version.zip` |
| release_pattern | `v#semver#` |

`minversion` ist noch offen: Eintragen, sobald die älteste getestete AvNav-Version feststeht.

## Release erstellen

Neue Versionen übernimmt der Katalog automatisch aus den GitHub-Releases (`update: github`). Ein Release entsteht so:

1. Version setzen (alle Stellen in einem Schritt):
   ```bash
   python3 scripts/set_version.py 2.2.0
   ```
   Das passt `logbuch/plugin.json`, `LOGBUCH_VERSION` in `plugin.mjs`, den Cache-Buster in `plugin.js` und die `?v=`-Parameter in `index.html` an.
2. Wie gewohnt testen: Tests im Repository, dann Testinstallation und AvNav-Neustart.
3. Committen und Tag pushen:
   ```bash
   git commit -am "Release v2.2.0"
   git tag v2.2.0
   git push origin main v2.2.0
   ```
4. Die GitHub Action `.github/workflows/release.yml` führt danach die Tests aus, baut `avnav-logbuch-plugin-2.2.0.zip` mit `scripts/build_release.py`, hängt ZIP und SHA256 an ein neues Release `v2.2.0` und markiert es als „Latest“.
5. Release-Notizen bei Bedarf auf GitHub ergänzen und die gelösten Issues mit dem Release-Link schließen.
6. Liveinstallation ausschließlich aus genau diesem Release-ZIP.

Das Release nicht zusätzlich von Hand anlegen, sonst schlägt die Action fehl, weil es das Release schon gibt.

Der Katalog prüft täglich, lädt das ZIP und vergleicht `logbuch/plugin.json` mit der Version des Releases.
