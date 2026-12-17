# Editorial theme upgrade

Extract into the existing Ot4man/Ot4man repository, replacing matching files. Keep your `.github/workflows/telemetry.yml` and unrelated files. This package changes the README headings and introduction, artwork, and terminal styling. All links, project descriptions, technical inventory, certification claims and terminal JavaScript commands are preserved.

```bash
git add README.md assets scripts docs
git commit -m "style: simplify developer profile"
git push origin main
```

The two contribution graphics contain the last verified public calendar snapshot (577 contributions, 124 active days, through 2026-12-17). Your existing workflow refreshes them with the same palette. No extra tokens or packages are required for the workflow. GitHub Pages must be enabled separately if not already enabled. GitHub native UI styles remain controlled by the viewer. This theme is optimized for dark mode, not light mode.

To regenerate the static panels: `python scripts/design.py`. To regenerate raster artwork: install Pillow and run `python scripts/artwork.py`. To refresh activity locally, use `python scripts/telemetry.py` with a suitable `GITHUB_TOKEN` in your environment. Never commit credentials.
