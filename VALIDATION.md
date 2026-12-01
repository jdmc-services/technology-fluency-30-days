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
