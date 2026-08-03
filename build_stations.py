#!/usr/bin/env python3
"""Regenerate the bundled UK station catalogue.

Source: https://github.com/davwheat/uk-railway-stations (ODbL, derived from
Trainline EU's dataset). It lists exactly the stations the National Rail Darwin
API can be queried for, which is the property the picker needs: a station the
user can choose but the board cannot answer for would be a bug.

ODbL obliges us to attribute the source (see the About section in
SettingsView) and to publish our modified copy. See DATA-LICENCE.md at the
repository root for the provenance chain and what the obligations cover;
publication of the derived database is still outstanding.

Usage:
    scripts/build_stations.py
"""

import json
import pathlib
import urllib.request

SOURCE = "https://raw.githubusercontent.com/davwheat/uk-railway-stations/main/stations.json"
OUT = (pathlib.Path(__file__).resolve().parent.parent
       / "MortlakeKit/Sources/MortlakeKit/Resources/stations.json")

# Coordinates are only used to pick the nearest station and render km pills,
# so 5 decimal places (about a metre) is plenty and keeps the file small.
PRECISION = 5
MIN_EXPECTED_ROWS = 2000

# The same bounds StationCatalogTests.testEveryRowIsWellFormed enforces on the
# output: Great Britain plus a margin, Shetland to the Channel, the Outer
# Hebrides to the Norfolk coast. Checking here means the script can't emit a
# row its own test would then reject.
LAT_RANGE = (49.0, 61.0)
LON_RANGE = (-8.5, 2.0)


def build(raw):
    seen = set()
    rows = []
    skipped = []
    for entry in raw:
        crs = (entry.get("crsCode") or "").strip().upper()
        name = (entry.get("stationName") or "").strip()
        if len(crs) != 3 or not name or crs in seen:
            continue
        # One malformed upstream row must not abort the whole regeneration:
        # a missing, null or non-numeric coordinate just loses that station.
        try:
            lat = float(entry["lat"])
            lon = float(entry["long"])
        except (KeyError, TypeError, ValueError):
            skipped.append("%s (%s): unusable coordinates" % (crs, name))
            continue
        if not (LAT_RANGE[0] <= lat <= LAT_RANGE[1]
                and LON_RANGE[0] <= lon <= LON_RANGE[1]):
            skipped.append("%s (%s): %f, %f is outside Great Britain"
                           % (crs, name, lat, lon))
            continue
        seen.add(crs)
        rows.append({
            "crs": crs,
            "name": name,
            "lat": round(lat, PRECISION),
            "lon": round(lon, PRECISION),
        })
    rows.sort(key=lambda row: row["name"])
    return rows, skipped


def main():
    with urllib.request.urlopen(SOURCE) as response:
        raw = json.load(response)
    rows, skipped = build(raw)
    for note in skipped:
        print("skipped %s" % note)
    if len(rows) < MIN_EXPECTED_ROWS:
        raise SystemExit(
            "refusing to write a suspiciously short catalogue: %d rows" % len(rows))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rows, separators=(",", ":"), ensure_ascii=False) + "\n")
    print("wrote %d stations to %s" % (len(rows), OUT))


if __name__ == "__main__":
    main()
