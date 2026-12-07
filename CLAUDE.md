# Project rules

Rules for Claude sessions working on this repository.

## Site and build

- The site is MkDocs Material (`mkdocs.yml`, pages under `docs/`). Every new page goes in the `nav`.
- The build must pass `mkdocs build --strict`. CI (`.github/workflows/pages.yml`) runs it on every pull request, after `python3 scripts/check_rules.py`.
- Keep `README.md` in step with every change: add new pages to its contents table and say what changed.

## Content

- Never reproduce Code text. Explain in plain words and cite the paragraph, so readers can read the rule in the PDF.
- Every number cites its paragraph or table and the edition it comes from (for example "Table 841.1.6-1, B31.8-2016").
- Math goes in `\( \)` (inline) or `\[ \]` (display) through arithmatex. Keep each equation short enough to read on a phone; split long ones over several lines.
- Use US units: psia, psig, psi, scfm, °F, °R, in., ft, ft³.

## The Manifold rules file

- `docs/data/b31-rules.json` is the single source of the B31 numbers that Manifold ([ArefAbdala/gas-dynamics-game](https://github.com/ArefAbdala/gas-dynamics-game)) checks.
- To change a number: change it here first, then the game's copy in `src/b31-data.js`. The game's CI compares the two and fails if they differ.
- `docs/study/manifold.md` lists every value in the file; `scripts/check_rules.py` fails the build if one is missing there.

## Pull requests

- Don't merge without the owner's yes.
- After a pull request merges, delete its branch, so no branches are left over.
