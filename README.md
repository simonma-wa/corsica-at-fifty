# Corsica at Fifty — May 23–29, 2027

GitHub Pages lookbook site and Garmin GPX bundle for the 5-day South-to-North road cycling trip across Corsica (**Bonifacio → Bastia**, pure tarmac, strictly under 100 km/day, climbs capped at 6–8%).

## What’s Included

```text
.
├── index.html                           # Standalone lookbook site (29 verified Corsica photos + lightbox + RSVP + GPX downloads)
├── .nojekyll                            # Serves static files cleanly on GitHub Pages
├── snap_to_roads.py                     # Optional 1-command script to snap GPX routes to dense road tarmac tracks via BRouter
├── README.md
└── gpx/
    ├── stage-1-bonifacio-zonza.gpx      # 71 km | ~1,600 m (D59 Bacinu, Sotta & Levie cafés, optional Bavella POI)
    ├── stage-2-zonza-ghisoni.gpx        # 83 km | ~1,800 m (D420/D69 Vaccia & Col de Verde, 3 village stops)
    ├── stage-3-ghisoni-corte.gpx        # 40–57 km | ~1,050 m (Col de Sorba, Vivario/Venaco, optional Scala di Santa Regina POIs)
    ├── stage-4-corte-saint-florent.gpx  # ~78 km | ~1,100 m (T30 Pietralba & D81 Bocca di Vezzu, avoids steep ramps)
    ├── stage-5-saint-florent-bastia.gpx # ~76 km | ~1,250 m (D80 Nonza/Canari turnaround + D81 Col de Teghime, optional Erbalunga)
    └── corsica-50-all-stages.gpx        # Full ~350 km South-to-North route with all 36 POIs
```

## Optional Step Before Pushing: Snap GPX Routes to Road Tarmac

The included `.gpx` files are GPX 1.1 Routes (`<rte>` + `<wpt>`) connecting verified shaping points. To upgrade all 6 files in `/gpx/` into dense, curve-by-curve Garmin `<trk>` tracks with SRTM elevation profiles using BRouter (`fastbike-lowtraffic`), run:

```bash
python3 snap_to_roads.py --inplace
```

*(Uses only the Python 3 standard library — no `pip install` needed. Original files are saved to `./gpx-backup/`.)*

## Deploy to GitHub Pages

1. Unzip the contents into your repository root.
2. Commit and push to `main`:

```bash
git add index.html .nojekyll README.md gpx/
git commit -m "Publish Corsica at Fifty May 2027 lookbook and Garmin GPX files"
git push
```

3. In GitHub, open **Settings → Pages → Build and deployment**, set Source to **Deploy from a branch** (`main` / `/root`), and save. Your site will be live in ~1–2 minutes.
