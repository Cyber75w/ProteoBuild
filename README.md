<p align="center">
  <img src="assets/proteobuild-logo.svg" alt="ProteoBuild" width="360">
</p>

<h1 align="center">From sequence to structure.</h1>

<p align="center">
  An interactive browser-based learning environment for amino acids, protein structure concepts, selected clinical variants, and protein-stability principles.
</p>

<p align="center">
  <a href="https://cyber75w.github.io/ProteoBuild/"><strong>Launch ProteoBuild ↗</strong></a>
  ·
  <a href="https://github.com/Cyber75w/ProteoBuild/issues">Report an issue</a>
</p>

<p align="center">
  <a href="https://github.com/Cyber75w/ProteoBuild/actions/workflows/quality-checks.yml"><img src="https://github.com/Cyber75w/ProteoBuild/actions/workflows/quality-checks.yml/badge.svg" alt="Site quality checks"></a>
  <img src="https://img.shields.io/badge/no_build_step-static_site-687b68" alt="Static site, no build step">
  <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License">
</p>

## Explore the interface

ProteoBuild is organized as a four-part learning path. The images below are screenshots of the application.

<p align="center">
  <img src="assets/screenshots/overview.png" alt="ProteoBuild home screen showing the four learning modules" width="100%">
</p>

<p align="center">
  <img src="assets/screenshots/sequence-editor.png" alt="Amino-acid sequence editor and curated variant explorer" width="82%">
</p>

<p align="center">
  <img src="assets/screenshots/secondary-structure.png" alt="Conceptual alpha-helix and beta-sheet lesson" width="48%">
  <img src="assets/screenshots/folding-model.png" alt="Idealized protein-folding teaching animation" width="48%">
</p>

<p align="center">
  <img src="assets/screenshots/stability-lab.png" alt="Illustrative temperature, pH, and salt stability controls" width="82%">
</p>

## Learning modules

| Module | What you can explore |
|---|---|
| **01 · Amino acids & primary structure** | Build or paste a sequence using the 20 standard amino-acid one-letter codes. Inspect residue classes, approximate charge, GRAVY hydropathy, and a sliding-window hydropathy profile. |
| **02 · Secondary structure** | Learn the concepts behind alpha helices and beta sheets. |
| **03 · 3D structure** | Explore an idealized teaching animation, change representations, or load a local PDB, ENT, or CIF structure file. |
| **04 · Stability lab** | Adjust temperature, pH, and salt conditions to see how an illustrative teaching score responds. |

### Curated variant examples

The sequence explorer includes four hand-curated educational examples:

- **HBB · p.Glu6Val** — sickle-cell disease
- **CFTR · p.Phe508del** — cystic fibrosis
- **HEXA · c.1277_1278insTATC** — Tay–Sachs disease
- **PAH · p.Arg408Trp** — phenylketonuria

Each example provides a reference/variant comparison, an explanatory mechanism, and links to external records. The collection is intentionally small and is not a comprehensive variant database.

## Try it

**Live site:** [cyber75w.github.io/ProteoBuild](https://cyber75w.github.io/ProteoBuild/)

To run locally, download or clone this repository and open `index.html` in a modern browser. There is no package installation, build command, or server-side component.

The sequence editor and learning content work locally. The 3D viewer requires an internet connection to load 3Dmol.js from cdnjs. DM Sans and DM Mono are requested from Google Fonts; system fonts are used as fallbacks.

## Project architecture

ProteoBuild is deliberately distributed as a small static site:

- `index.html` contains the page structure, styles, module navigation, application logic, and educational datasets.
- `assets/` contains the logo, icon, interface screenshots, and SVG previews.
- `docs/` records the current architecture and scientific-method notes.
- `tests/` contains dependency-free checks for local links and required page metadata.
- `.github/workflows/` runs the repository checks on pushes and pull requests.

This keeps the project easy to run and host. The trade-off is that the application logic is currently concentrated in one HTML file; splitting it into modules is a future refactoring task, not a requirement for using the site.

## Scientific scope and limitations

ProteoBuild is an **educational visualization**, not a diagnostic, clinical, or research prediction tool.

- The folding animation blends a random chain into a fixed idealized model. It is not molecular dynamics and does not predict a sequence's native fold.
- The stability score is a simple illustrative formula driven by sliders. It is not an experimental measurement or protein-specific stability prediction.
- The secondary-structure diagrams are conceptual teaching diagrams.
- Sequence statistics are calculations on the sequence entered by the user. The charge estimate is approximate and does not model residue-specific pKa values or three-dimensional context.
- Suggested salt bridges and disulfide partners are sequence heuristics. They do not establish that an interaction forms in a real protein.
- The variant explorer contains four curated examples. It does not classify pathogenicity or determine a person's diagnosis, phenotype, treatment, or risk.
- The structure viewer displays a user-selected structure; it does not validate, predict, or repair that structure.

For the calculation definitions and assumptions, see [Scientific methods and assumptions](docs/scientific-methods.md). For the implementation overview, see [Architecture](docs/architecture.md).

## Privacy and dependencies

There is no account, analytics backend, or project server. Saved sequences, theme choice, and module completion are stored in `localStorage` in the current browser profile; they are not synchronized between devices. The app does not send entered sequences to a ProteoBuild backend.

The page makes external requests to cdnjs for 3Dmol.js and Google Fonts for typography. Those providers may receive the usual connection metadata associated with loading external resources.

## Accessibility and compatibility

The interface includes native form controls, visible focus styling, responsive layouts, and a reduced-motion preference. Some navigation and status content is updated dynamically; comprehensive screen-reader and keyboard testing across browsers remains future work. Please report accessibility issues through [GitHub Issues](https://github.com/Cyber75w/ProteoBuild/issues).

## Development

No build tool is required. Run the repository checks with Python 3:

```bash
python3 tests/check_site.py
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidance and [CHANGELOG.md](CHANGELOG.md) for project updates.

## License

ProteoBuild is distributed under the [MIT License](LICENSE). Third-party libraries and services retain their own licenses and terms; see the dependency notes above.
