# Contributing to ProteoBuild

Thanks for taking an interest in ProteoBuild. Bug reports, scientific corrections, accessibility improvements, and carefully scoped code changes are welcome.

## Before opening an issue

- Check whether the issue has already been reported.
- Include the browser and operating system you tested.
- Describe the exact steps to reproduce a problem and what you expected to happen.
- For scientific corrections, include a reliable source such as a primary paper, UniProt record, NCBI resource, or established textbook.

## Development setup

1. Fork and clone the repository.
2. Open `index.html` in a modern browser. No build step or package installation is needed.
3. Make a focused change and test the affected learning modules.
4. Run the repository checks:

   ```bash
   python3 tests/check_site.py
   ```

5. Open a pull request describing the change and how it was tested.

## Contribution principles

- Preserve the lightweight, static-site workflow unless a strong reason justifies a new dependency.
- Keep the application usable when optional external services are unavailable.
- Do not silently change scientific assumptions or present illustrative values as measured data.
- Keep clinical variant descriptions sourced and appropriately qualified.
- Avoid adding personal or sensitive data, API keys, tokens, or credentials.
- Prefer accessible labels, keyboard-operable controls, visible focus states, and reduced-motion support.
- Keep pull requests focused and explain any behavior change.

## Scientific content

When proposing a scientific change, identify whether it affects a calculated sequence property, an educational illustration, a curated variant description, or a reference link. Include the source and explain any assumptions. ProteoBuild is an educational resource and must not be presented as a diagnostic or clinical prediction tool.

## Reporting security issues

Do not publish secrets, private data, or exploitable details in a public issue. Contact the repository maintainer privately through GitHub instead.
