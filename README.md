<p align="center">
  <img src="assets/proteobuild-logo.svg" alt="ProteoBuild — protein learning and structure explorer" width="420">
</p>

<h1 align="center">From sequence to structure.</h1>

<p align="center">An interactive, browser based guide to amino acids, protein structure concepts, selected clinical variants, and stability ideas.</p>

<p align="center"><strong>Single-file HTML · No build step · GitHub Pages ready</strong></p>

## Screenshots

Real screenshots from the app show the overview, sequence editor, secondary structure lesson, 3D teaching model, and stability lab.

<p align="center"><img src="assets/screenshots/overview.png" alt="ProteoBuild overview with four learning modules and scientific scope note" width="100%"></p>

<p align="center"><img src="assets/screenshots/sequence-editor.png" alt="Amino acid sequence editor and curated clinical mutation explorer" width="62%"></p>

<p align="center">
  <img src="assets/screenshots/secondary-structure.png" alt="Conceptual alpha helix and beta sheet lesson" width="48%">
  <img src="assets/screenshots/folding-model.png" alt="Idealized protein folding teaching animation" width="48%">
</p>

<p align="center"><img src="assets/screenshots/stability-lab.png" alt="Illustrative temperature, pH, salt, and stability controls" width="62%"></p>

## Features

- Build and edit sequences using the 20 standard amino acid one letter codes, or paste a sequence in plain text or FASTA format.
- Review sequence length, residue classes, approximate net charge, mean Kyte–Doolittle hydropathy (GRAVY), and a nine residue hydropathy profile.
- Explore four curated examples: HBB p.Glu6Val, CFTR p.Phe508del, HEXA c.1277_1278insTATC, and PAH p.Arg408Trp. Each case includes a reference/variant comparison, an explanatory summary, and links to external references.
- View conceptual α-helix and β-sheet diagrams.
- Animate an idealized teaching model, change its representation, and load a local PDB, ENT, or CIF file for display.
- Adjust temperature, pH, and salt sliders in an illustrative stability lab.
- Save sequences and module progress in the current browser.
- Use the responsive interface and light/dark themes.

## Run locally

No build step or package installation is required. Open `index.html` in a modern browser. For the 3D library, use an internet connection; other lessons and sequence tools are available without it.

## GitHub Pages

This repository is a static site and can be served from GitHub Pages. In the repository settings, select **Pages**, choose the `main` branch and `/ (root)` as the publishing source, then save. The application is at the repository root as `index.html`.

The 3D display loads 3Dmol.js 2.0.4 from cdnjs, and the page requests DM Sans and DM Mono from Google Fonts. If those services are unavailable or blocked, the 3D viewer or custom fonts will not load; the rest of the app is designed to remain usable. Browser storage and clipboard behavior may vary by browser and hosting context.

## Scientific scope and limitations

ProteoBuild is an educational visualization, not a diagnostic, clinical, or research prediction tool. Its folding animation blends a random chain into a fixed idealized model; it is not molecular dynamics and does not predict a sequence's fold. The stability score is an illustrative slider formula, not a measurement or protein-specific stability prediction. The secondary structure diagrams are conceptual. Sequence statistics are computed from the entered amino acid sequence using the values embedded in the page; the net charge estimate is approximate and does not model residue-specific pKa values or structure. The suggested salt bridges and disulfides are sequence heuristics and do not establish that those interactions form.

The mutation explorer contains four hand-curated examples, not a comprehensive or clinically reviewed variant database. It compares example sequences and summarizes mechanisms; it does not determine pathogenicity, genotype, phenotype, treatment, or an individual's risk. See the linked records in the app for source details and consult qualified clinical resources for medical questions. The uploaded structure viewer displays a user-selected structure; it does not validate, predict, or repair that structure.

## Dependencies and privacy

There is no build system or server-side component. 3Dmol.js and Google Fonts are external CDN dependencies. Saved sequences, theme choice, and module completion are stored in browser `localStorage` on the current device/profile. The app has no account or synchronization feature. It does not transmit entered sequences to a project backend; loading a remote font or 3D library does make requests to the corresponding CDN providers.

## Accessibility notes

The interface uses native buttons, inputs, visible focus styling, responsive layouts, and a reduced-motion preference. The navigation is a set of buttons rather than a semantic `<nav>` landmark, and some dynamically updated status and visualization content may not be announced by assistive technology. Keyboard and screen-reader behavior should be reviewed in target browsers before relying on it as an accessible learning resource.

## License

This repository is distributed under the MIT License; see [`LICENSE`](LICENSE). The bundled page also loads 3Dmol.js and Google Fonts from their respective providers, as described above.
