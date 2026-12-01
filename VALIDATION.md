# Validation and verification boundaries

Release baseline: `5cc8d3b6f34449d66ba222a6dd63a20836940d4b`.

## Scope

Thirty original topic records generate thirty HTML lessons, Markdown companions, conceptual SVG diagrams, synthetic inputs and worksheets. The ten original day folders and all original resource files are preserved. README changes presentation; its original bytes are archived at `legacy/README-original.md`.

## Checks performed during the build

- `python scripts/validate.py`: content completeness, all 30 deliverable sets, original-file SHA-256 comparisons, document structure, local assets and anchors, selected exercise calculations, read-only automation failure handling and synthetic SQL aggregation.
- `node --check assets/app.js`: JavaScript syntax.
- Generator reproducibility is checked by rebuilding and comparing tracked files in CI.
- External references are checked separately; network denials and timeouts are recorded as unverified rather than automatically called broken links.

The final release notes identify public deployment and browser checks actually completed. This file does not claim that an unpublished page is live.

## Not established by these checks

All external Packet Tracer, Windows, Linux, firewall, cloud, hypervisor, container, identity, SIEM, radio and real-time communication extensions are reviewed instructions, not executed integration tests in every external environment. Tool labels, versions, licensing and account requirements can change. No production infrastructure, public target or real identity system was tested.

The website uses no backend, remote model, analytics or authenticated grading. Browser-local reflections and completion records are editable practice material. No employment, certification, compliance or production-security effectiveness is established by a quiz or lab.

## Learner evidence

Record actual environment versions and tests. Distinguish observed results, supplied model results and planned tests. Show a failure and correction where performed. Never substitute screenshots or expected answers for tests you did not run.

## Release verification — December 1, 2026

- Release PR #2 passed GitHub Actions validation and merged as `bf78ce462eb48f7f1efda5ad5d1faef6a4764eca`.
- Initial Pages deployment run `46746032507` completed successfully.
- All 30 topic HTML pages, homepage, two HTML guides and all 30 downloadable worksheets returned HTTP 200 and matched the generated source bytes (63 files).
- Cloud-browser checks exercised DNS search (two matches), Practical AI filtering (four matches), wrong and correct quiz feedback, practice completion, reflection saving, persistence after reload and the synthetic CSV download. QA notes and completion were cleared through the UI afterward.
- Browser review confirmed the OSI/TCP-IP table and source references render on Topic 2.
- Desktop appearance was inspected. Responsive CSS is present; no claim is made of a full mobile-device or assistive-technology audit.
- Reference checking covered 104 official URLs: 94 returned HTTP 200; 10 returned 403 and remain unverified from the automated environment. None returned 404. Denials do not establish broken public links.
- Open Technology integration PR #5 adds only three navigation/documentation updates; pre-existing href/src references in both changed HTML pages were compared and preserved.
