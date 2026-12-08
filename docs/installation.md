# Installation

Das Plugin wird als Benutzer-Plugin (ZIP) installiert. Das Release-ZIP enthält genau einen Ordner `logbuch/` mit allen Plugin-Dateien und den Exportwerkzeugen unter `logbuch/tools/`.

AvNav legt Benutzer-Plugins im Datenverzeichnis unter `plugins/` ab und zeigt sie mit dem Präfix `user-` an. Dieses Plugin erscheint daher als `user-logbuch`.

## Voraussetzungen

- AvNav auf Linux oder Raspberry Pi
- nicht unter AvNav für Android (der Python-Teil wird dort nicht ausgeführt)
- Python 3 aus der AvNav-Installation, keine zusätzlichen Pakete

## Variante 1: AvNav-Plugin-Katalog

Sobald das Plugin im [AvNav-Plugin-Katalog](https://wellenvogel.github.io/avnav-plugin-catalog/) gelistet ist, das Plugin dort auswählen und über die Pluginverwaltung von AvNav installieren.

## Variante 2: Release-ZIP über die Pluginverwaltung

1. Das aktuelle `avnav-logbuch-plugin-<version>.zip` von der [Releases-Seite](https://github.com/Surfer2010/avnav-logbuch-plugin/releases/latest) herunterladen.
2. In AvNav die Pluginverwaltung öffnen und das ZIP hochladen.

## Variante 3: Manuell entpacken

Typische Datenverzeichnisse:

| Installation | Pluginverzeichnis |
|---|---|
| Debian-Paket | `/var/lib/avnav/plugins/` |
| Raspberry-Pi-Image | `/home/pi/avnav/data/plugins/` |

```bash
cd /var/lib/avnav/plugins        # bzw. /home/pi/avnav/data/plugins
sudo unzip /pfad/zu/avnav-logbuch-plugin-<version>.zip
sudo chown -R avnav:avnav logbuch  # Benutzer je nach Installation anpassen
sudo systemctl restart avnav
```

Backups des alten Pluginordners **nicht** innerhalb von `plugins/` ablegen, weil AvNav dort jeden Ordner als Plugin lädt.

## Variante 4: Aus dem Repository

Siehe [update.md](update.md) und `tools/install_or_update.sh`.

## Prüfen

```bash
journalctl -u avnav -n 100 --no-pager | grep -i logbuch
```

Im Browser `http://AVNAV-IP:8080` öffnen. Die Logbuch-Widgets und die Logbuch-Ansicht sollten verfügbar sein.
