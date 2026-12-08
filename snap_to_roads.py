#!/usr/bin/env python3
"""
snap_to_roads.py — Convert the Corsica at Fifty GPX route (<rte>) files into dense,
turn-by-turn road-snapped Garmin GPX tracks (<trk>) with SRTM elevation via BRouter.

Usage:
    python3 snap_to_roads.py            # Writes road-snapped files into ./gpx-snapped/
    python3 snap_to_roads.py --inplace  # Replaces ./gpx/*.gpx in place (backs up originals to ./gpx-backup/)

Uses only Python 3 standard library (no pip install needed).
"""
import argparse
import pathlib
import shutil
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

GPX_NS = "http://www.topografix.com/GPX/1/1"
ET.register_namespace("", GPX_NS)

BROUTER_URL = "https://brouter.de/brouter"
PROFILE = "fastbike-lowtraffic"  # Pure tarmac road-bike profile


def snap_file(src_path: pathlib.Path, out_path: pathlib.Path) -> None:
    src_tree = ET.parse(src_path)
    src_root = src_tree.getroot()

    rte = src_root.find(f"{{{GPX_NS}}}rte")
    if rte is None:
        print(f"Skipping {src_path.name} (already snapped or no <rte> element).")
        return

    rte_name = rte.findtext(f"{{{GPX_NS}}}name", default=src_path.stem[:15])
    rte_desc = rte.findtext(f"{{{GPX_NS}}}desc", default="")
    rtepts = rte.findall(f"{{{GPX_NS}}}rtept")

    lonlats = "|".join(f"{pt.attrib['lon']},{pt.attrib['lat']}" for pt in rtepts)
    params = urllib.parse.urlencode({
        "lonlats": lonlats,
        "profile": PROFILE,
        "alternativeidx": "0",
        "format": "gpx",
        "timode": "0",
    })
    url = f"{BROUTER_URL}?{params}"
    print(f"Snapping {src_path.name} ({len(rtepts)} shaping points)...")

    req = urllib.request.Request(url, headers={"User-Agent": "CorsicaAtFifty-GPX-Builder/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        routed_xml = resp.read()

    routed_root = ET.fromstring(routed_xml)

    out_root = ET.Element("gpx", {
        "version": "1.1",
        "creator": "Corsica at Fifty (BRouter fastbike-lowtraffic road-snapped)",
        "xmlns": GPX_NS,
    })

    meta = src_root.find(f"{{{GPX_NS}}}metadata")
    if meta is not None:
        out_root.append(meta)

    for wpt in src_root.findall(f"{{{GPX_NS}}}wpt"):
        out_root.append(wpt)

    for trk in routed_root.findall(f"{{{GPX_NS}}}trk"):
        name_el = trk.find(f"{{{GPX_NS}}}name")
        if name_el is None:
            name_el = ET.Element(f"{{{GPX_NS}}}name")
            trk.insert(0, name_el)
        name_el.text = rte_name
        desc_el = ET.SubElement(trk, f"{{{GPX_NS}}}desc")
        desc_el.text = rte_desc
        out_root.append(trk)

    ET.ElementTree(out_root).write(out_path, encoding="utf-8", xml_declaration=True)
    trkpts = out_root.findall(f".//{{{GPX_NS}}}trkpt")
    print(f"  -> Saved {out_path} ({len(trkpts)} road-snapped trackpoints)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Snap Corsica at Fifty GPX routes to paved tarmac via BRouter.")
    parser.add_argument("--inplace", action="store_true", help="Overwrite ./gpx/*.gpx in place (saves backup in ./gpx-backup/).")
    args = parser.parse_args()

    base = pathlib.Path(__file__).parent
    src_dir = base / "gpx"
    files = sorted(src_dir.glob("*.gpx"))
    if not files:
        raise SystemExit(f"No .gpx files found in {src_dir}")

    if args.inplace:
        backup_dir = base / "gpx-backup"
        backup_dir.mkdir(exist_ok=True)
        for f in files:
            shutil.copy2(f, backup_dir / f.name)
        print(f"Backed up originals to {backup_dir}")
        for gpx_file in files:
            snap_file(gpx_file, gpx_file)
            time.sleep(1.5)
        print("\nDone! ./gpx/ is now road-snapped and ready to push to GitHub Pages.")
    else:
        out_dir = base / "gpx-snapped"
        out_dir.mkdir(exist_ok=True)
        for gpx_file in files:
            snap_file(gpx_file, out_dir / gpx_file.name)
            time.sleep(1.5)
        print("\nDone! Copy ./gpx-snapped/*.gpx into ./gpx/ (or re-run with --inplace) before pushing.")


if __name__ == "__main__":
    main()
