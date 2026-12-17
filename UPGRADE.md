# O4 Studio V4 — Theme upgrade

1. Extract this ZIP into the root of your existing `Ot4man/Ot4man` repository, replacing matching files. Merge folders; do not delete existing files.
2. `README.md` is byte-for-byte identical to the published V3.1 README. You can leave it untouched. All 20 referenced assets are included.
3. Commit `assets/`, `scripts/`, and `docs/` (plus this guide if desired). The existing `.github/workflows/telemetry.yml` is intentionally not included or modified.
4. Run **Actions → O4 telemetry → Run workflow** to refresh the contribution visuals. The included galaxy and city are a snapshot of the live calendar already published through 2026-12-17 (577 contributions, 124 active days). The Python generators keep the new color scheme on future refreshes.
5. If GitHub Pages is already enabled, your terminal redeploys after the push. If not, Settings → Pages → Deploy from a branch → main → /docs.

```bash
git add assets scripts docs
git commit -m "style: launch O4 Studio V4"
git push origin main
```

`python scripts/design.py` regenerates the SVG panels. `python scripts/artwork.py` regenerates the hero GIF and six project PNGs (requires Pillow, optional local Inter fonts, with a system-font fallback). The existing telemetry workflow requires no new dependencies. The terminal commands and logic are unchanged. GitHub's native Markdown, profile background and sidebar cannot be recolored by a README.
