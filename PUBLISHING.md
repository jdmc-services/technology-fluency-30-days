# Publishing and recovery

The repository name and existing content paths are preserved. The new root HTML homepage is additive; README is updated and its exact previous text is retained at `legacy/README-original.md`.

## Maintenance

1. Create a branch from the latest main.
2. Edit curriculum records or original assets. Never add secrets or real records.
3. Run `python scripts/build.py` and `python scripts/validate.py`.
4. Review the exact diff. Original legacy content hashes must still match the baseline unless a separate correction is explicitly intended.
5. Open a pull request and inspect checks and affected content.
6. Merge the approved scope. The Pages workflow validates and deploys main automatically.
7. Check the public homepage, a representative topic, its downloads and existing links.

GitHub Pages must be configured to use GitHub Actions. No third-party hosting, paid services or scheduled content-generation automation is required. Future content changes still require an authorized edit; automatic deployment does not mean unattended authorship.

## Rollback

Revert the release merge commit in a new branch and pull request; run validation and merge. Pages will republish the prior source state. Preserve newer unrelated work rather than reset or force-push main. This release never renames the repository or removes original day folders.

## Scope

New original topic content, website assets, evidence templates and validation/publishing scripts are in this repository. Cross-links lead to existing Open Technology and BrewByte pages. A small navigation addition in Open Technology can link back after this site is live; no existing lesson needs replacement.
