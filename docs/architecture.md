# Architecture

## Overview

ProteoBuild is a client-side static website. The current implementation is intentionally small and does not require a build system, package manager, database, or application server.

## Main entry point

`index.html` currently contains:

- The document metadata and four learning-module sections.
- CSS variables for light and dark themes, layout rules, responsive behavior, and reduced-motion support.
- Navigation and module-progress behavior.
- The amino-acid property table and sequence-editor interactions.
- Curated sequence data and variant-explorer presentation.
- The conceptual structure/folding view and 3Dmol.js integration.
- The illustrative stability score and browser-local persistence helpers.

## Static assets

`assets/` contains brand SVGs, screenshots, and illustrative SVG previews. The screenshots are documentation images; the application itself is rendered from `index.html`.

## External runtime dependency

The 3D viewer loads 3Dmol.js 2.0.4 from cdnjs. Google Fonts supplies DM Sans and DM Mono. The site has no bundled package manager dependencies.

If a CDN is unavailable, the 3D viewer or custom typefaces may not load. Other page content is designed to remain usable.

## Browser storage

The app uses browser `localStorage` for saved sequences, theme selection, and module completion. The storage helper catches access errors so the rest of the page can continue when storage is blocked. Data is local to the browser profile and is not synchronized.

## Quality checks

`tests/check_site.py` performs static checks for required document metadata and local file references. GitHub Actions runs this check on pushes and pull requests.

These checks do not replace browser-based functional, visual, accessibility, or scientific validation.

## Future engineering opportunities

- Split the inline styles, data, and behavior into maintainable modules without changing the no-build deployment model.
- Add browser automation for the sequence editor, variant explorer, theme, local storage, and 3D viewer fallback.
- Add a documented browser and screen-reader test matrix.
- Add dependency update monitoring for the externally loaded 3D library.
