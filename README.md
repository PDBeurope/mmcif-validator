# PDBe mmCIF Validator

<img src="img/logo-validator.png" alt="PDBe mmCIF Validator" width="200">

**Version 0.2.7**

Real-time VS Code extension, standalone Python tool, and online validator for mmCIF/CIF files.

- [![PyPI](https://img.shields.io/pypi/v/pdbe-mmcif-validator?label=PyPI&color=blue)](https://pypi.org/project/pdbe-mmcif-validator/)
- [![VS Code Marketplace](https://img.shields.io/badge/VS%20Marketplace-install-blue)](https://marketplace.visualstudio.com/items?itemName=PDBEurope.pdbe-mmcif-validator)
- [![Open VSX](https://img.shields.io/open-vsx/v/PDBEurope/pdbe-mmcif-validator?label=Open%20VSX)](https://open-vsx.org/extension/PDBEurope/pdbe-mmcif-validator)
- [![Overview demo](https://img.shields.io/badge/demo-overview-red?logo=youtube)](https://www.youtube.com/watch?v=CCkC9Bc6FY8)
- [![Metadata completeness demo](https://img.shields.io/badge/demo-metadata%20completeness-red?logo=youtube)](https://www.youtube.com/watch?v=li7ETeSA8FI)
- [GitHub Releases](https://github.com/PDBeurope/mmcif-validator/releases)
- [Extension documentation](vscode-extension/README.md)
- [Python script documentation](vscode-extension/python-script/README.md)

<p align="center">
  <strong>====&gt; <a href="https://wwwdev.ebi.ac.uk/pdbe/mmcif-validator/">Try this online</a> &lt;====</strong>
</p>

## Table of contents

- [Overview](#overview)
- [Features](#features)
- [Quick start](#quick-start)
- [Requirements](#requirements)
- [Documentation](#documentation)
- [What's new](#whats-new)
- [Releases](#releases)
- [Contributing](#contributing)
- [Acknowledgments](#acknowledgments)
- [License](#license)

## Overview

The PDBe mmCIF Validator provides comprehensive validation of mmCIF files against CIF dictionaries, available in three ways:

- **Visual Studio Code extension** — real-time validation with error highlighting as you edit ([Marketplace](https://marketplace.visualstudio.com/items?itemName=PDBEurope.pdbe-mmcif-validator) · [Open VSX](https://open-vsx.org/extension/PDBEurope/pdbe-mmcif-validator))
- **Standalone Python script / PyPI package** — command-line tool and library for batch processing and CI/CD ([PyPI](https://pypi.org/project/pdbe-mmcif-validator/))
- **Online validator (under development)** — try it in the browser at [wwwdev.ebi.ac.uk/pdbe/mmcif-validator](https://wwwdev.ebi.ac.uk/pdbe/mmcif-validator/)

All implementations share the same validation engine, ensuring consistent results across different usage scenarios.

[![Overview demo](https://img.shields.io/badge/demo-overview-red?logo=youtube)](https://www.youtube.com/watch?v=CCkC9Bc6FY8)

## Features

### Validation
<img align="right" width="220" src="img/validation.png" alt="Validation checks against the mmCIF dictionary">

- **Dictionary flexibility** — Works with PDBx/mmCIF dictionary or any CIF dictionary format
- **Works out-of-the-box** — No configuration required (uses default dictionary URL)
- **No dependencies** — Python script uses only standard library

The validator performs comprehensive checks including:

- Item definition validation
- Mandatory item presence (category-aware)
- Enumeration value validation
- Data type validation (including regex patterns from dictionary)
- Range constraints (strictly allowed vs advisory)
- Atom occupancy (total occupancy over 1.0 is an error; occupancy below 0.1 is a warning)
- Sequence–model mismatch (modeled residue type vs `_entity_poly_seq`; unmodelled residues are ignored)
- Parent/child category relationships
- Foreign key integrity
- Composite key validation
- Complex operation expression parsing
- Duplicate category and item detection (loop and frame format)

For detailed information about all validation checks and error severity levels, see [Validation Checks](vscode-extension/python-script/README.md#validation-checks) in the Python script README. For VS Code configuration options, see [Configuration](vscode-extension/README.md#configuration).

<br clear="all">

### Metadata completeness

<img align="right" width="220" src="img/metadata_completeness.png" alt="Metadata completeness score and missing items">

The **metadata completeness** score (0–100%) reflects missing categories and items against method-aware mandatory lists (X-ray / EM / NMR from bundled lists), including an entity-source group where any one of several categories is sufficient, and deposition-mandatory items from the dictionary. Available in the VS Code extension (Status bar and **Metadata Completeness** view in the Explorer sidebar) and in JSON output from the Python script. Missing categories and items (including row-level missing or invalid values) are listed in the sidebar and Output channel; validation errors count as not filled. If the experimental method cannot be determined from the file, only common categories are used and the score is capped at 50%.

[![Metadata completeness demo](https://img.shields.io/badge/demo-metadata%20completeness-red?logo=youtube)](https://www.youtube.com/watch?v=li7ETeSA8FI)

<br clear="all">

### Editor integration
<img align="right" src="img/editor_features.png" alt="VS Code editor with syntax highlighting and validation errors">

- **Real-time validation** — Automatically validates mmCIF/CIF files as you edit (VS Code extension)
- **Error highlighting** — Errors and warnings highlighted directly in the editor with precise character positioning
- **Syntax highlighting** — Full syntax highlighting for CIF files
- **Hover information** — Hover over values to see corresponding tags and data blocks
- **Configurable validation timeout** — Increase timeout for very large files (extension setting, default 60s, max 10 min)

<br clear="all">

## Quick start

### Try online

Open the [online validator](https://wwwdev.ebi.ac.uk/pdbe/mmcif-validator/) (under development) and upload or paste a mmCIF/CIF file — no install required.

### VS Code extension

Install from the [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=PDBEurope.pdbe-mmcif-validator) or [Open VSX](https://open-vsx.org/extension/PDBEurope/pdbe-mmcif-validator), then open any `.cif` file. The extension works out-of-the-box and downloads the **public** PDBx/mmCIF dictionary (V50). See the [extension README](vscode-extension/README.md) for detailed documentation, including how to switch to the internal dictionary.

### Dictionaries

Most users should validate against the **public** dictionary (V50), which is the default:

`https://mmcif.wwpdb.org/dictionaries/ascii/mmcif_pdbx_v50.dic`

Advanced users who need the **internal** dictionary (V5) can use:

`http://mmcif.pdb.org/dictionaries/ascii/mmcif_pdbx.dic`

In the VS Code extension, replace `mmcifValidator.dictionaryUrl` with that internal URL (**File → Preferences → Settings**, search for `mmcifValidator.dictionaryUrl`). Leave `mmcifValidator.dictionaryPath` empty. Full steps are in the [extension README](vscode-extension/README.md#which-dictionary).

### Standalone Python script

```bash
pip install pdbe-mmcif-validator
validate-mmcif --url https://mmcif.wwpdb.org/dictionaries/ascii/mmcif_pdbx_v50.dic model.cif
```

Or run from a clone:

```bash
python vscode-extension/python-script/validate_mmcif.py --url https://mmcif.wwpdb.org/dictionaries/ascii/mmcif_pdbx_v50.dic model.cif
python vscode-extension/python-script/validate_mmcif.py --file mmcif_pdbx.dic model.cif
```

For the internal dictionary, pass `--url http://mmcif.pdb.org/dictionaries/ascii/mmcif_pdbx.dic` instead.

See the [Python script README](vscode-extension/python-script/README.md) for detailed usage and library API.

## Requirements

- **Python 3.7 or higher** — Required for the extension and standalone script
- **Internet connection** (optional) — Only needed if using the default dictionary URL or the online validator

## Documentation

- **[Extension Documentation](vscode-extension/README.md)** — Complete guide for VS Code extension users
- **[Python Script Documentation](vscode-extension/python-script/README.md)** — Command-line usage and API details
- **[Testing Suite](testing/README.md)** — Regression test suite (run validator on CIFs, diff against baseline)
- **[Cross-check Rules Catalog](docs/cross_check_rules_catalog.txt)** — Generated catalog of grouped cross-check rules

## What's new

See the full [CHANGELOG](vscode-extension/CHANGELOG.md).

Release **0.2.7** ports additional DepUI parity cross-checks (title/defocus thresholds, collection date, related-accession uniqueness, related-exp DOI policy, ORCID duplicates) and blocks identical highest-shell and overall low resolution (`DAOTHER-11119`).

Release **0.2.6** checks each polymer against the entity source category selected by `_entity.src_method` (`man` → `_entity_src_gen`, `nat` → `_entity_src_nat`, `syn` → `_pdbx_entity_src_syn`).

Release **0.2.5** validates against the public PDBx/mmCIF dictionary (V50) by default. The internal dictionary (V5) is available by setting `mmcifValidator.dictionaryUrl`.

Release **0.2.4** fixes packaging so the bundled CA file is included under the `rules` package (setuptools rejects an empty package-data key).

Release **0.2.3** republishes the 0.2.2 fixes after correcting invalid TOML in `pyproject.toml` that blocked the PyPI build.

Release **0.2.2** fixes dictionary loading in the VS Code extension: a set `dictionaryPath` now takes precedence over the default URL, and HTTPS dictionary downloads work on Windows Python installs with a missing system CA path (bundled Mozilla CA bundle).

Release **0.2.1** reports duplicate dictionary category keys. A repeated `_audit_author.pdbx_ordinal`, or any other `_category_key.name`, is an error on each repeated row. Missing key values (`?` / `.`) are skipped. The existing `entity`, `struct_asym`, and `entity_poly` messages are unchanged.

Release **0.2.0** stores cross-check rules in `rules/data/cross_checks.cif` instead of the grouped JSON files. Validation findings are unchanged.

Release **0.1.97** adds occupancy checks (total occupancy of an atom over 1.0 is an error; occupancy below 0.1 is a warning) and sequence–model mismatch (a modeled residue that disagrees with `_entity_poly_seq` is an error; unmodelled sequence residues are ignored).

Release **0.1.96** includes completeness category lists and cross-check JSON in the PyPI wheel, so `pip install` users get the same metadata completeness scoring as a source checkout.

Release **0.1.95** adds a single-row join fallback for `pdbx_diffrn_id` linked cross-checks when the target row omits the PDBx id (for example `_reflns.number_obs` vs `_refine.ls_number_reflns_obs`).

Release **0.1.94** fixes hover tag assignment in loops that contain semicolon-delimited text fields, so continuation lines and closing `;` are not counted as extra values.

Release **0.1.93** treats non-loop dictionary range endpoints as exclusive (matching DDL and OneDep) and flags `_pdbx_item.mandatory_code yes` items as missing when the category is present.

Release **0.1.92** documents and automates the cross-check rules catalog workflow (`tools/generate_cross_check_rules_catalog.py`), including guidance to regenerate the catalog whenever `rules/data/cross_checks_*.json` changes.

Release **0.1.91** adds JSON-first procedural cross-checks, pairwise date-order and within-category uniqueness cross-checks, quoted-empty loop parsing, dictionary-enum and selector-gated cross-reference runtime coverage, and related cross-check refinements. Release **0.1.9** introduced the scalable grouped JSON rule framework (rule engine, shared utilities, toggles).

## Releases

Pre-built VS Code extension packages (`.vsix`) are published on the [GitHub Releases](https://github.com/PDBeurope/mmcif-validator/releases) page. To install a specific version, download the `.vsix` from the desired release and install it via **Extensions → ⋯ → Install from VSIX...**.

Releases are created from git tags (e.g. `v0.1.97`). Pushing a version tag triggers a GitHub Action that builds the extension and attaches the `.vsix` to the corresponding release.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## Acknowledgments

This extension includes syntax highlighting and hover functionality based on work by Heikki Kainulainen (hmkainul) from the [vscode-cif extension](https://github.com/hmkainul/vscode-cif). Used under MIT License.

## License

MIT

## Author

Deborah Harrus, Protein Data Bank in Europe (PDBe), EMBL-EBI
