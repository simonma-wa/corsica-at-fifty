# Corsica at Fifty — May 23–29, 2027 (Optimized Scenic Edition)

GitHub Pages lookbook site and Garmin GPX bundle for the 5-day South-to-North road cycling trip across Corsica (**Bonifacio → Bastia**, 100% pure tarmac, strictly under 100 km/day, max 1,500 m climbing/day, max 6–7% climb grades).

## What’s Included

```text
.
├── index.html                           # Standalone lookbook site (31 verified Corsica photos + lightbox + RSVP + GPX downloads)
├── .nojekyll                            # Serves static files cleanly on GitHub Pages
├── snap_to_roads.py                     # Optional 1-command script to snap GPX routes to dense road tarmac tracks via BRouter
├── README.md
└── gpx/
    ├── stage-1-bonifacio-solenzara.gpx  # ~85–92 km | ~800–1,000 m (Santa Giulia, Palombaggia, Porto-Vecchio, Pinarello, Solenzara)
    ├── stage-2-solenzara-ghisoni.gpx    # ~58 km | ~900–1,050 m (Ghisonaccia, Defile de l'Inzecca, Lac de Sampolo, Defile des Strette)
    ├── stage-3-ghisoni-corte.gpx        # ~40 km | ~1,050 m (~78 km / ~1,450 m w/ Scala di Santa Regina; Col de Sorba max 6.9%)
    ├── stage-4-corte-saint-florent.gpx  # ~78 km | ~1,100 m (Ponte-Leccia, T30 Pietralba, D81 Bocca di Vezzu max 6.0%)
    ├── stage-5-saint-florent-bastia.gpx # ~76 km | ~1,250 m (D80 Nonza/Canari turnaround + D81 Col de Teghime max 6.5% + opt. Erbalunga)
    └── corsica-50-all-stages.gpx        # Full ~345–405 km South-to-North route with all embedded POIs
```

## Recommended Before Pushing: Snap GPX Routes to Road Tarmac

The included `.gpx` files are GPX 1.1 Routes (`<rte>` + `<wpt>`) connecting verified shaping points. To upgrade all 6 files in `/gpx/` into dense, curve-by-curve Garmin `<trk>` tracks with SRTM elevation profiles via BRouter (`fastbike-lowtraffic`), run:

```bash
python3 snap_to_roads.py --inplace
```

*(Uses only the Python 3 standard library — no `pip install` needed. Original files are saved to `./gpx-backup/`.)*

## Deploy to GitHub Pages

1. Unzip the contents into your repository root (replace old `stage-1` and `stage-2` GPX files if updating an existing repo).
2. Commit and push to `main`:

```bash
git add index.html .nojekyll README.md gpx/
git commit -m "Update Corsica at Fifty to max-1500m scenic route (Bonifacio to Bastia)"
git push
```

3. In GitHub, open **Settings → Pages → Build and deployment**, set Source to **Deploy from a branch** (`main` / `/root`), and save.
