# O4 System V3 — installation

1. Extract this ZIP into the root of your existing `Ot4man/Ot4man` profile repository. Preserve hidden `.github/` files and merge with any existing workflows. Do not delete unrelated files.
2. Review the README and commit/push to your default branch.
3. Enable GitHub Actions if necessary. Open **Actions → O4 telemetry → Run workflow**. The workflow uses the repository's built-in `GITHUB_TOKEN` with contents write permission. No personal token is needed for the public calendar; organization or branch rules may block writes. Scheduled runs are daily at 06:23 UTC. The initial SVGs explicitly say they are awaiting sync; a failed sync preserves the last committed artwork. The API calendar may differ from your signed-in view, particularly for private contributions.
4. Enable the terminal: **Settings → Pages → Build and deployment → Deploy from a branch → main (or your default branch) → /docs → Save**. The default project URL for this repository is `https://ot4man.github.io/Ot4man/`; edit the README link if you use a custom domain or different path. You can also open `docs/index.html` locally without a server. No real shell, backend, external scripts or credentials are involved.
5. Confirm both images render on the profile and the terminal URL works. SVG animation support can vary by client; all SVGs have static fallbacks built into their first frame.

## Development

`python3 scripts/design.py` regenerates the engineering, credentials, missions and footer SVGs. `GITHUB_TOKEN=... python3 scripts/telemetry.py` requests public contribution data from GitHub GraphQL and regenerates the galaxy and city. Do not commit tokens. `python3 scripts/telemetry.py --pending` resets both to the honest first-sync placeholders. No Python packages are required.

The original project artwork and identity GIF are preserved. Update project statuses and credentials manually as they change. GitHub Actions and GitHub Pages need activation in your account; they are not deployed by this package.
