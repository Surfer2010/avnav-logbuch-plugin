#!/usr/bin/env python3
"""Setzt die Plugin-Version an allen Stellen, die beim Release passen müssen.

- logbuch/plugin.json            "version"
- logbuch/plugin.mjs             var LOGBUCH_VERSION
- logbuch/plugin.js              Cache-Buster import("./plugin.mjs?v=...")
- logbuch/index.html             ?v=... an CSS- und JS-Dateien

Beispiel: python3 scripts/set_version.py 2.2.0
"""

import argparse
import json
import re
from pathlib import Path

SEMVER = re.compile(r"^\d+\.\d+\.\d+$")


def replace_once_or_more(path: Path, pattern: str, replacement: str) -> None:
    text = path.read_text(encoding="utf-8")
    new_text, count = re.subn(pattern, replacement, text)

    if count == 0:
        raise RuntimeError(f"Kein Versionseintrag gefunden in {path}")

    path.write_text(new_text, encoding="utf-8")
    print(f"{path}: {count} Stelle(n)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("version")
    version = parser.parse_args().version

    if not SEMVER.match(version):
        raise SystemExit(f"Ungültige Version {version!r}, erwartet z. B. 2.2.0")

    plugin = Path(__file__).resolve().parent.parent / "logbuch"

    plugin_json = plugin / "plugin.json"
    data = json.loads(plugin_json.read_text(encoding="utf-8"))
    data["version"] = version
    plugin_json.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"{plugin_json}: version = {version}")

    replace_once_or_more(
        plugin / "plugin.mjs",
        r'var LOGBUCH_VERSION = "[^"]*";',
        f'var LOGBUCH_VERSION = "{version}";',
    )
    replace_once_or_more(
        plugin / "plugin.js",
        r'import\("\./plugin\.mjs\?v=[^"]*"\)',
        f'import("./plugin.mjs?v={version}")',
    )
    replace_once_or_more(
        plugin / "index.html",
        r'((?:logbuch-view|logbuch-theme)\.(?:css|js))\?v=[^"]*"',
        rf'\1?v={version}"',
    )


if __name__ == "__main__":
    main()
