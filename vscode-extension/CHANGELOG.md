# Change Log

All notable changes to the PDBe mmCIF Validator extension will be documented in this file.

# Released

## [Unreleased]

## [0.2.7] - 2026-12-01

### Added

- **DepUI parity cross-checks**: title length and EM defocus value thresholds; collection date not after today; case-insensitive duplicate `_pdbx_database_related.db_id`; related-experimental DOI whitelist/blacklist policy; ORCID duplicate checks across author/contact categories. New `_validator_rule_value_threshold` family and procedural kinds support these rules.
- **Shell vs overall resolution**: highest-shell low resolution must not equal overall low resolution (`DAOTHER-11119`); refine-shell linked checks use `also_match` so only the lowest-resolution bin is compared.

### Changed

- **Version bump**: Updated extension/package/docs version references from `0.2.6` to `0.2.7`.

## [0.2.6] - 2026-11-13

### Fixed

- **Polymer source cross-reference**: `_entity_poly.entity_id` is checked against the source category selected by `_entity.src_method` (`man` → `_entity_src_gen`, `nat` → `_entity_src_nat`, `syn` → `_pdbx_entity_src_syn`). A polymer is no longer required to appear in every source category present in the file. A missing `src_method` skips the check. The selected category is required even when that category is absent.

### Changed

- **Version bump**: Updated extension/package/docs version references from `0.2.5` to `0.2.6`.

## [0.2.5] - 2026-11-13

### Changed

- **Default dictionary**: Validation uses the public PDBx/mmCIF dictionary (V50) by default (`https://mmcif.wwpdb.org/dictionaries/ascii/mmcif_pdbx_v50.dic`). The internal dictionary (V5) is available by setting `mmcifValidator.dictionaryUrl` to `http://mmcif.pdb.org/dictionaries/ascii/mmcif_pdbx.dic`.
- **Dictionary cache per URL**: Each dictionary URL is cached under its own filename, so switching between the public and internal dictionaries does not reuse the other file.
- **Version bump**: Updated extension/package/docs version references from `0.2.4` to `0.2.5`.

## [0.2.4] - 2026-11-13

### Fixed

- **PyPI package-data config**: Moved `cacert.pem` into `rules/` and listed it under `tool.setuptools.package-data.rules`. The previous empty-string key (`"" = ["cacert.pem"]`) is rejected by current setuptools.

### Changed

- **Version bump**: Updated extension/package/docs version references from `0.2.3` to `0.2.4`.

## [0.2.3] - 2026-11-13

### Fixed

- **PyPI build parse error**: Removed an invalid trailing comma after `version` in `pyproject.toml` so `python3 -m build` succeeds.

### Changed

- **Version bump**: Updated extension/package/docs version references from `0.2.2` to `0.2.3`.

## [0.2.2] - 2026-11-11

### Fixed

- **Local dictionary path ignored**: `mmcifValidator.dictionaryPath` now takes precedence over the default `dictionaryUrl`, so a local dictionary works without clearing the URL setting.
- **Dictionary download SSL failures on Windows**: HTTPS dictionary downloads (including the HTTP→HTTPS redirect from `mmcif.pdb.org`) now use a bundled Mozilla CA bundle when the Python install’s default CA path is missing, fixing `CERTIFICATE_VERIFY_FAILED` / “Failed to download dictionary” errors.

### Changed

- **Version bump**: Updated extension/package/docs version references from `0.2.1` to `0.2.2`.

## [0.2.1] - 2026-10-23

### Added

- **Dictionary category-key uniqueness**: Values of `_category_key.name` must be unique within a category. A repeated key, including a composite key, is an **error** on each repeated row. The message matches the existing duplicate-key form (`Duplicate _audit_author.pdbx_ordinal in this file: 1. Each _audit_author.pdbx_ordinal must appear at most once.`). Missing key values (`?` / `.`) are skipped. Loop-style category keys in the dictionary are parsed, not only single-line keys.
- **Explicit uniqueness messages kept**: `entity`, `struct_asym`, and `entity_poly` still use their `_validator_rule_uniqueness` messages and are not reported a second time.

### Changed

- **Version bump**: Updated extension/package/docs version references from `0.2.0` to `0.2.1`.

## [0.2.0] - 2026-10-01

### Changed

- **Cross-check rules are stored as mmCIF**: The grouped rule files under `rules/data/cross_checks_*.json` are now one file, `rules/data/cross_checks.cif`. Each family is a `_validator_rule_*` loop. The family runners are unchanged and still see the same rule documents, so validation findings match the JSON-backed validator. Procedural checks stay Python functions selected by `kind`; the CIF holds their parameters and messages. `rule_groups.json` is unchanged.
- **Version bump**: Updated extension/package/docs version references from `0.1.97` to `0.2.0`.

## [0.1.97] - 2026-09-17

### Added

- **Atom occupancy checks**: Alternate locations of the same atom (model, chain, residue number, insertion code, atom name) are summed. A **total occupancy greater than 1.0** is an **error** (OneDep-style “at least one occupancy > 1”). An individual `_atom_site.occupancy` **below 0.1** is a **warning**. Missing occupancy (`?` / `.`) is skipped. Thresholds and messages are data-driven in `cross_checks_procedural_validators.json`.
- **Sequence–model mismatch**: Modeled polymer residues are compared with `_entity_poly_seq`. Unmodelled sequence residues are ignored. A modeled residue whose `comp_id` disagrees with the sequence is an **error** (OneDep-style “Residue (A ASP 145) does not match with the residue 'GLU' in sequence”). Mapping uses `_atom_site.label_seq_id` when present; otherwise a sliding window of residue types is used (for deposition files that omit `label_seq_id`). Comparison is exact (`MSE` does not match `MET`).
  - **Out of scope**: deposition files that carry no `_entity_poly_seq` (sequence only in `_entity_poly.pdbx_seq_one_letter_code`) are skipped, and no one-letter fallback is attempted on purpose. In such files `_atom_site.label_seq_id` is frequently not registered to `_entity_poly` — it may be renumbered 1..N over modeled residues only, or jump across a mismatch so the residue lands on a matching letter elsewhere in the sequence. Comparing on it yields hundreds of false mismatches per chain while missing the single real one, so reporting nothing is the deliberate choice. Detecting that class needs the alignment re-derived rather than trusted (candidate signals: `label_seq_id`/`auth_seq_id` continuity, and cross-chain comparison of chains sharing a sequence).

### Added (tests)

- Regression CIFs for occupancy total over 1, valid altloc sums of 1.0, occupancy below 0.1, occupancy exactly 0.1, occupancy exactly 1.0, and missing occupancy.
- Regression CIFs for sequence–model mismatch (label_seq_id path, missing label_seq_id window, unmodelled residues, exact `MSE` vs `MET`).

### Changed

- **Version bump**: Updated extension/package/docs version references from `0.1.96` to `0.1.97`.

## [0.1.96] - 2026-09-15

### Fixed

- **PyPI package data**: Completeness category lists (`completeness/*.list`) and cross-check JSON (`rules/rule_groups.json`, `rules/data/*.json`) were omitted from the published wheel. A `pip install` then reported metadata completeness as 0% with `method_detected: null` (and skipped JSON-driven cross-checks). `pyproject.toml` now declares `package-data` and `MANIFEST.in` includes those files in sdist and wheel.

### Changed

- **Version bump**: Updated extension/package/docs version references from `0.1.95` to `0.1.96`.

## [0.1.95] - 2026-09-03

### Added

- **Linked cross-check single-row fallback**: Rules in `cross_checks_linked_presence_and_comparison.json` may set `"fallback": "single_row_if_key_missing"`. If the join key does not match, the target category has exactly one row, and that row’s join key is missing, the singleton target is used. Opted in for `pdbx_diffrn_id` comparisons (including `_reflns.number_obs` vs `_refine.ls_number_reflns_obs`) so files that omit `_refine.pdbx_diffrn_id` are still checked. Keys that are present and disagree are not joined.

### Added (tests)

- Regression CIFs for missing-key fallback, matching keys, disagreeing keys, and two refine rows without a key.

### Changed

- **Version bump**: Updated extension/package/docs version references from `0.1.94` to `0.1.95`.

## [0.1.94] - 2026-08-18

### Fixed

- **Hover on semicolon-delimited loop values**: CIF hover now treats `;...;` text fields as a single loop value (STAR/CIF: `;` opens and closes only as the first character of a line). Continuation lines and the closing `;` are no longer counted as extra tokens, so later columns keep the correct tag. This fixes cases such as `_pdbx_seq_map_depositor_info`, where a following `entity_id` was shown as `one_letter_code`.

### Changed

- **Version bump**: Updated extension/package/docs version references from `0.1.93` to `0.1.94`.

## [0.1.93] - 2026-08-18

### Fixed

- **Exclusive single-pair ranges**: Non-loop `_item_range` / `_pdbx_item_range` bounds are now exclusive, matching DDL and OneDep. A value of `0.000` against `_item_range.minimum 0.0` / `maximum .` (for example `_reflns_shell.pdbx_Rpim_I_all` and `pdbx_Rrim_I_all`) is reported as an **error**, not only an advisory warning.
- **Deposition-mandatory items**: Items with `_pdbx_item.mandatory_code yes` (required for PDB deposition, even when `_item.mandatory_code` is `no`) are now flagged when the category is present. Missing items and unfilled values (`?`, `.`, empty) are errors. This covers `_refine.pdbx_ls_cross_valid_method` and other deposition-mandatory dictionary items.

### Added

- **Regression tests**: `test_item_range_exclusive_zero.cif`, `test_pdbx_mandatory_cross_valid_method_missing.cif`, and `test_pdbx_mandatory_cross_valid_method_unknown.cif`.

### Changed

- **Version bump**: Updated extension/package/docs version references from `0.1.92` to `0.1.93`.

## [0.1.92] - 2026-04-23

### Added

- **Cross-check rules catalog workflow**: Added `tools/generate_cross_check_rules_catalog.py` to generate `docs/cross_check_rules_catalog.txt` directly from `vscode-extension/python-script/rules/data/cross_checks_*.json`.

### Changed

- **Documentation**: Updated docs/readmes to document cross-check catalog generation and explicitly require rerunning the generator whenever JSON cross-check rule files are added or modified.
- **Version bump**: Updated extension/package/docs version references from `0.1.9` to `0.1.92`.

## [0.1.91] - 2026-04-22

### Added

- **Uniqueness cross-checks**: Added `rules/data/cross_checks_uniqueness.json` and `_run_uniqueness` for duplicate keys within a category (`entity.id`, `struct_asym.id`, `entity_poly.entity_id`), with synthetic regression CIFs.
- **Date order cross-checks**: Added `rules/data/cross_checks_pairwise_date_order.json` and `_run_pairwise_date_order` for same-row chronological checks on `_pdbx_database_status` (initial deposition vs coordinates / release request / form vs initial / begin vs end processing), with `mmcif_datetime_tuple` parsing (`yyyy-mm-dd` and optional `yyyy-mm-dd:hh:mm`) in `rules/utils.py`.
- **Procedural validators (JSON-first)**: Added `rules/data/cross_checks_procedural_validators.json` and runtime dispatch in the imported cross-check rule group for depUI-style checks: wavelength list vs `pdbx_diffrn_protocol` (including empty `pdbx_wavelength_list` when protocol is LAUE or SINGLE WAVELENGTH), `pdbx_database_related` / `pdbx_struct_ref_seq_depositor_info` accession formats, conditional accession and integrative `source_name` on `pdbx_initial_refinement_model`, and poly-ALA warnings on `entity_poly.pdbx_seq_one_letter_code`. Synthetic regression CIFs and `testing/README.md` rows cover these cases.
- **Loop parsing**: Quoted empty values (`''` / `""`) in loop rows are now preserved as empty strings so columns stay aligned with headers (required for empty-wavelength procedural tests and correct row shape elsewhere).
- **Imported cross-check runtime coverage**: Added execution support for `cross_checks_dictionary_enum.json` (dictionary detail compatibility checks), `makeMandatorySubtypes` in `cross_checks_required_if_any_present.json`, and selector-gated execution (`expt`/`code`) for `cross_checks_cross_reference_full.json`.
- **Runtime context hooks for selectors/subtypes**: Added optional runtime context support for `entry_subtypes`, `experiment_modes`, and `requested_codes`, with conservative fallback (selector-gated rules are skipped when required context is unavailable).
- **Dictionary detail mapping support**: Extended dictionary parsing to capture enumeration detail mappings (`enumeration_details`) from `_item_enumeration.detail` and `_pdbx_item_enumeration.detail` for cross-item compatibility validation.
- **Targeted regression inputs**: Added synthetic regression CIFs for dictionary-enum checks, subtype-gated mandatory checks, cross-reference selector-gated behavior, pairwise date order, within-category uniqueness, and procedural validators; updated `testing/README.md` accordingly.

### Changed

- **Conditional required (refine vs initial model)**: When `pdbx_initial_refinement_model` is present, the cross-check that required `refine.pdbx_starting_model` for molecular replacement no longer runs (supersedes legacy `_refine.pdbx_starting_model`). Implemented via optional `skip_if_any_category_present` on rules in `cross_checks_conditional_required.json`.
- **Cross-check diagnostics rendering**: Added centralized message-template rendering in imported cross-check runtime to resolve placeholders consistently and strip unresolved placeholder tokens from user-facing diagnostics.

## [0.1.9] - 2026-04-22

### Added

- **Python rules framework**: Added shared rule utilities (`rules/utils.py`) and shared operator helpers (`rules/operators.py`) for reusable cross-check operations.
- **Rule engine/registry**: Added `RuleEngine` and `RULE_GROUP_REGISTRY` to register and execute additional cross-check rule groups in a plug-in style.
- **Configurable rule toggles**: Added `rules/rule_groups.json` with `enabled_rule_groups` and `disabled_rule_groups` to control active rule groups without code edits.
- **Grouped cross-check import**: Added an internal importer to extract external cross-check definitions into grouped JSON datasets under `rules/data/cross_checks_*.json` (`pairwise`, `linked`, `conditional required`, `conditional regex`, `conditional enumeration`, and related families).
- **Grouped JSON cross-check source**: Added consolidated cross-check families in `rules/data/cross_checks_*.json` so future imports stay aligned with source constants.
- **Imported runtime coverage**: Added execution of pairwise comparison, linked presence/comparison, conditional required, conditional regex, conditional enumeration, conditional category-item, required-if-any-present, and cross-reference-full families.
- **Message formatting improvements**: Added harmonized sentence style across rule families and runtime replacement for compared-value placeholders (`[{item2CrossValue}]`).
- **Documentation update**: Added Python README guidance for rule-group authoring and grouped JSON family conventions.

## [0.1.83] - 2026-04-08

### Added

- **VS Code — loop folding**: Added a CIF folding provider so `loop_` blocks can be collapsed/expanded reliably in large files (ends at next structural keyword or EOF).
- **VS Code — loop context labels**: Added inline loop labels that show the loop category name after `loop_` (derived from the first loop tag, e.g. `loop_ atom_site`) to make folded sections easier to identify.
- **VS Code — loop symbols for navigation**: Added a CIF document-symbol provider that emits loop symbols (e.g. `loop_ _atom_site.group_PDB`) for improved Outline/Sticky Scroll context.

## [0.1.82] - 2026-03-25

### Added

- **VS Code**: The `mmcif.validate` command is declared under `contributes.commands` with title **mmCIF: Validate** and category **mmCIF**, so it appears in the Command Palette alongside the existing handler in code.

### Changed

- **Python packaging**: `pyproject.toml` lists `metadata_completeness` in `py-modules` and `packages = ["completeness"]`, so the metadata-completeness module and the `completeness` package (mandatory category lists and helpers) are included in wheel/sdist installs.
- **VS Code — validation subprocess errors**: When the Python process exits with a positive code and stdout is not valid protocol JSON, the extension now treats any non-zero exit code (not only `1`). The diagnostic message prefers an `Error: …` line from stderr, otherwise trimmed stderr, otherwise a short message that includes the exit code.
- **VS Code — default Python command**: `mmcifValidator.pythonPath` defaults to empty; when unset, the extension uses `python` on Windows and `python3` on Linux and macOS. This matches systems such as Ubuntu 24.04 where `python` is not installed and only `python3` is available (previously required manually setting `python3`).

## [0.1.81] - 2026-03-17

### Added
- **Testing suite** (`testing/`): Regression test suite for the validator.
  - **Runner**: `testing/run_validation_suite.py` runs the validator on all CIFs, saves combined output for diff-based regression (baseline vs output).
  - **Test files** in `testing/cif_files/`:
    - **Real PDB entries** (6ijw, 6qvt, 6ssp, 7q5a, 8ozl, 8pps, 8pwh, 8q6j): Exercise metadata completeness and method detection (NMR, X-ray, EM).
    - **Synthetic tests** (`test_*.cif`): Duplicate item/category, format error (entity_poly), loop row mismatch, multiple data blocks, value out of range, type checks (pdb_id/date), enumeration (em_software.name), asym_id validity, mandatory missing, foreign-key missing parent, composite FK, undefined items, advisory range warning, multi-line and quoted loop values.
  - **Default dictionary**: Suite uses the same dictionary URL as the extension (`http://mmcif.pdb.org/dictionaries/ascii/mmcif_pdbx.dic`) by default; optional `--dict` for a local path or other URL.
  - **Documentation**: `testing/README.md` with usage, regression workflow, and a table describing each test file and the case(s) it covers.

### Changed

- **Validator robustness and dictionary parsing**
  - **loop handling**: Fixed a parsing bug where a `loop_` immediately followed by key–value pairs of the same category was not recorded as a loop block. The validator now sees both the loop and the subsequent frame block, so malformed sections produce duplicate/format errors as expected.
  - **Asym ID validation**: Values for `_atom_site.label_asym_id` and `_atom_site.auth_asym_id` are now validated against the `asym_id` type regex (alphanumeric chain IDs) when available in the dictionary, rejecting values such as `B:Axp`.
  - **Loop-style item definitions**: The dictionary parser now understands item definitions that use a `loop_` over `_item.name`, `_item.category_id`, and `_item.mandatory_code` (e.g. `_atom_site.auth_asym_id`), so these items are included in `dictionary.items` and participate fully in type/mandatory checks.
  - **PDBx enumerations**: Added support for `_pdbx_item_enumeration` loops in dictionaries. Items like `_em_software.name` now load their enumerations correctly and out-of-enumeration values are reported as errors.

- **Deterministic reporting for easier diffing**
  - **Error/warning order**: Validation errors and warnings are now sorted by category, item, severity (errors before warnings), and line number before being printed and included in the JSON output. This makes repeated runs stable and improves readability.
  - **Metadata completeness output**: The `metadata_completeness` object now reports `missing_categories` in alphabetical order and `missing_items` sorted by category, item, row index, and row key (when present). This stabilises the order of missing categories/items across runs and makes regression diffs more meaningful.

## [0.1.71] - 2026-03-16

### Added
- **Metadata completeness indicator**: Percentage score showing how complete the file metadata is (mandatory categories and items from completeness lists and dictionary).
  - **Status bar**: Shows "Metadata: X%" with method (xray/em/nmr or "method unknown"); tooltip lists missing categories/items.
  - **Output channel**: "Metadata completeness" section with percentage, method, missing categories, and missing items (with row/key and "[validation error]" where applicable).
  - **Metadata Completeness view**: Sidebar view in Explorer with summary, "Missing categories", and "Missing items" (expandable).
- **Row-level checks**: Every row in a mandatory loop category must have all mandatory items filled; missing or `?`/`.` values count as not filled; percentage = filled/total.
- **Method detection**: Experimental method (xray/em/nmr) inferred from file categories; when unknown, only common categories are used and score is capped at 50%.
- **Validation errors as not filled**: Items with a validation error (severity "error") are counted as not filled and listed in missing items with "validation error"; second pass includes errors in mandatory categories even when the item is not deposition-mandatory in the dictionary.
- **Python**: `metadata_completeness` module, `completeness` package (mandatory category lists, including an entity-source group where at least one category must be present), `dict_parser` deposition-mandatory items (`_pdbx_item.mandatory_code`); protocol extended with `MetadataCompleteness` (missing_categories, missing_items, has_validation_error) and JSON `metadata_completeness` field.

### Changed
- Validation script always outputs JSON (with optional `metadata_completeness`) on both success and failure so the extension can show metadata completeness info.
- Status bar tooltip directs users to "Output channel or Metadata Completeness in Explorer sidebar" for missing items.

### Improved
- **Metadata completeness when switching tabs**: When you have multiple .cif files open, switching to another tab updates the status bar and Metadata Completeness tree to show the result for the active file using cached results (no re-validation).

## [0.1.6] - 2026-03-03

### Changed
- **Extension refactor**: Split `extension.ts` into separate modules (validation, hover, config, dictionary, types); extension entry point only registers commands and initialises.
- **Dictionary download**: Extension now delegates dictionary download to the Python script (single implementation). Cache path is shared (`mmcif-validator-cache` in temp directory).
- **Script–extension protocol**: Formalised IO between Python script and extension:
  - **protocol.py**: `ValidationResult` / `ValidationErrorItem`, `ScriptFailure` with `error_code` and `message`, `ErrorCode` constants (DICT_NOT_FOUND, CIF_NOT_FOUND, DOWNLOAD_ERROR, UNKNOWN_ERROR). Script prints JSON on both success and script-level failure.
  - Extension parses script-failure JSON and shows user-facing messages by error code.

### Added
- **Python: download-dictionary subcommand**: `python validate_mmcif.py download-dictionary --url URL [--output PATH]` downloads the dictionary to the shared cache (or optional path) and prints `{"path": "..."}` or script-failure JSON.
- **Python: new modules**:
  - **protocol.py** – IO schema and error codes for script–extension communication.
  - **mmcif_types.py** – `ItemValue`, `ValidationError`, and exception classes.
  - **download.py** – `get_cache_dir()`, `get_cached_dictionary_path()`, `download_dictionary()`.
  - **dict_parser.py** – `DictionaryParser` (dictionary file parsing).
  - **cif_parser.py** – `MmCIFParser` (mmCIF file parsing).
  - **validator.py** – `MmCIFValidator` (validation logic).
- **pyproject.toml**: New modules listed in `py-modules` for packaging.

### Improved
- **Python structure**: `validate_mmcif.py` is now a thin CLI/orchestration layer (~265 lines); parser and validator classes live in dedicated modules for maintainability.

# [Unreleased]

## [0.1.5] - 2026-02-27

### Added
- **Python validator as library**: The Python validator can be used from other code (e.g. prerelease pipelines) as well as from the CLI
  - **Library entry point**: `validate(dict_path, cif_path)` and `ValidatorFactory.validate(dict_path, cif_path)` return a list of `ValidationError`; no process exit when used as a library
  - **Custom exceptions**: `DictionaryNotFoundError`, `CifNotFoundError`, `DownloadError` (and base `MmCIFValidatorError`) so callers can catch and handle errors instead of the process exiting
  - **Logging**: Replaced `print` with the standard `logging` module (`logger`) so the validator integrates with existing logging configuration
- **PyPI packaging**: The Python validator is packaged for PyPI as `pdbe-mmcif-validator`
  - Install with `pip install pdbe-mmcif-validator`; provides a `validate-mmcif` console script
  - `pyproject.toml` in `vscode-extension/python-script` with metadata, entry point, and Python 3.7+ support
- **README**: New "Library usage" section in the Python script README with install, basic usage, URL download example, logging integration, and exception reference

### Improved
- **Python validator structure**: Refactored for both CLI and library use
  - **ValidatorFactory**: Single factory method that parses dictionary, parses mmCIF, and runs validation (used by both `main()` and library callers)
  - **Split validation**: `MmCIFValidator.validate()` split into smaller methods (`_validate_duplicate_blocks`, `_validate_undefined_and_mandatory_items`, `_validate_item_values`, etc.) with shared helpers (`_present_values`, `_advisory_message`, etc.)
  - **Typing**: `severity` now uses `Literal["error", "warning"]`; item values use a named tuple `ItemValue` (line_num, value, global_column_index, local_column_index) instead of raw tuples
  - **Exit behaviour**: `sys.exit()` is only called from `main()`; library code raises exceptions so callers can handle failures

## [0.1.4] - 2026-02-26

### Added
- **Duplicate category and item detection**: Validator now reports dictionary-breaking errors when a category or item is duplicated
  - **Duplicate category**: Same category appears in more than one loop block or in more than one frame (non-loop) block; reported once per category with line of first duplicate
  - **Duplicate item**: Same item name appears twice in a loop header, twice in a frame block, or in two blocks of the same category; reported with line of first occurrence
  - Works for both loop format (`loop_` with multiple columns) and frame format (item–value pairs)

## [0.1.3] - 2026-02-25

### Added
- **Configurable validation timeout**: Validation timeout can be set in extension settings (`mmcifValidator.validationTimeoutSeconds`). Default 60 seconds, range 5–600 seconds (10 minutes max). Use a longer timeout for very large mmCIF files to avoid "Validation timed out" messages.

## [0.1.2] - 2025-12-11

### Added
- **Composite key validation**: Validates that combinations of multiple child items together match corresponding combinations in parent categories
  - Example: In `pdbx_entity_poly_domain`, the combination of `begin_mon_id` + `begin_seq_num` must match a row in `entity_poly_seq` where `mon_id` + `num` appear together as a pair
  - Ensures data integrity for complex multi-item relationships where individual values might exist but not in the required combination
- **Operation expression validation**: Parses and validates complex operation expressions used in assembly definitions
  - Supports expressions like `(1)`, `(1,2,5)`, `(1-4)`, `(1,2)(3,4)`, and `(X0)(1-5,11-15)`
  - Validates that all referenced operation IDs exist in `_pdbx_struct_oper_list.id`
  - Particularly important for virus assemblies where expressions like `(1-60)` reference multiple operations
- **Dictionary caching**: Extension automatically caches the dictionary locally for one month
  - Balances dictionary freshness with download efficiency
  - Dictionary updates are usually released in conjunction with OneDep software releases (average update frequency ~43 days)
- **Error vs warning severity distinction**: Clear separation between mandatory constraint violations (errors) and advisory issues (warnings)
  - **Errors** (red underline): Missing mandatory items, enumeration violations, data type mismatches, strictly allowed range violations, parent category missing, foreign key integrity violations, composite key violations, invalid operation expression references
  - **Warnings** (yellow underline): Undefined items, advisory range violations
- **Range validation distinction**: Distinguishes between strictly allowed and advisory boundary conditions
  - **Strictly Allowed Boundary Conditions** (`_item_range`): Violations reported as **errors**
  - **Advisory Boundary Conditions** (`_pdbx_item_range`): Violations reported as **warnings** with "Out of advisory range:" prefix
- **Category-aware validation**: Only checks mandatory items for categories that are actually present in the mmCIF file
  - Reduces false positives by not checking mandatory items for categories that don't exist in the file

### Improved
- **Enhanced validation output**: Updated validation messages to clearly distinguish between errors and warnings
- **Standalone Python script**: Enhanced JSON output now includes precise character positions and column indices for programmatic error handling
  - Exit codes: 0 for success, 1 for errors (useful for CI/CD integration)

## [0.1.1] - 2025-12-09

### Improved
- **Precise error highlighting**: Validation errors now highlight the exact problematic value, not just the line or item name
  - For loop data: Highlights the specific value in the correct column, even when the same value appears multiple times
  - For non-loop items: Highlights the value instead of the item name
  - Works correctly even when rows span multiple lines
- **Enhanced JSON output**: Added `start_char`, `end_char`, and `column` fields to JSON output for precise error positioning
- **Improved advisory range messages**: Messages now distinguish between values outside allowed ranges vs. advisory ranges
  - Uses "advised value" when value is within allowed range but outside advisory range
  - Uses "allowed value" when value is outside the allowed range entirely

## [0.1.0] - 2025-12-05

### Added
- Initial release of PDBe mmCIF Validator
- Real-time validation of mmCIF/CIF files against the PDBx/mmCIF dictionary or any CIF dictionary
- Support for validating against local dictionary files or downloading from URL
- Automatic detection of dictionary files in workspace
- Error and warning highlighting in the editor
- Command palette command for manual validation
- Configuration options for dictionary path/URL and Python path
- **Validation checks**:
  - Item definition validation
  - Mandatory item validation (category-aware)
  - Enumeration value validation
  - Data type validation (automatic regex-based validation for types like email, phone, orcid_id, pdb_id, fax, plus hardcoded validations for dates, integers, floats, booleans)
  - Range validation
  - Parent/child category relationship validation
  - Foreign key integrity validation
- **Editor features**:
  - Syntax highlighting for CIF files
  - Hover information showing tag names and data block context
  - Automatic validation on file open, save, and changes (1-second debounce)
- **Standalone Python script**: Fully functional standalone validation script that can be used independently of VSCode
  - Command-line interface for batch processing
  - JSON output for programmatic use
  - No external dependencies (uses only Python standard library)
  - Works with PDBx/mmCIF dictionary or any CIF dictionary format

