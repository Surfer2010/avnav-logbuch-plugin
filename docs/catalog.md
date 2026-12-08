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

## Regeln für Releases

Damit der Katalog neue Versionen automatisch übernimmt (`update: github`):

1. Version an allen drei Stellen gleich setzen: `logbuch/plugin.json`, `LOGBUCH_VERSION` in `logbuch/plugin.mjs`, Cache-Buster in `logbuch/plugin.js`.
2. ZIP mit `scripts/build_release.py` bauen. Es enthält genau den Ordner `logbuch/` und prüft Versionen sowie die Beschreibungslänge (höchstens 80 Zeichen).
3. Git-Tag **und** Release-Name `v<version>` (z. B. `v2.1.0`).
4. ZIP als Release-Asset `avnav-logbuch-plugin-<version>.zip` anhängen.
5. Release als „Latest“ markieren (keine Vorabversion).

Der Katalog prüft täglich, lädt das ZIP und vergleicht `logbuch/plugin.json` mit der Version des Releases.
