# PDBe mmCIF Validator - Python Script

<img src="https://raw.githubusercontent.com/PDBeurope/mmcif-validator/main/img/logo-validator.png" alt="PDBe mmCIF Validator" width="200">

**Version 0.2.6**

A standalone Python script and PyPI package to validate mmCIF/CIF files against the PDBx/mmCIF dictionary or any CIF dictionary.

- [![PyPI](https://img.shields.io/pypi/v/pdbe-mmcif-validator?label=PyPI&color=blue)](https://pypi.org/project/pdbe-mmcif-validator/)
- [![VS Code Marketplace](https://img.shields.io/badge/VS%20Marketplace-install-blue)](https://marketplace.visualstudio.com/items?itemName=PDBEurope.pdbe-mmcif-validator)
- [![Open VSX](https://img.shields.io/open-vsx/v/PDBEurope/pdbe-mmcif-validator?label=Open%20VSX)](https://open-vsx.org/extension/PDBEurope/pdbe-mmcif-validator)
- [![Overview demo](https://img.shields.io/badge/demo-overview-red?logo=youtube)](https://www.youtube.com/watch?v=CCkC9Bc6FY8)
- [![Metadata completeness demo](https://img.shields.io/badge/demo-metadata%20completeness-red?logo=youtube)](https://www.youtube.com/watch?v=li7ETeSA8FI)
- [GitHub repository](https://github.com/PDBeurope/mmcif-validator)
- [Extension documentation](../README.md)

<p align="center">
  <strong>====&gt; <a href="https://wwwdev.ebi.ac.uk/pdbe/mmcif-validator/">Try this online</a> &lt;====</strong>
</p>

See the full [CHANGELOG](../CHANGELOG.md).

## Features

### Validation

<img align="right" width="220" src="https://raw.githubusercontent.com/PDBeurope/mmcif-validator/main/img/validation.png" alt="Validation checks against the mmCIF dictionary">

- **Dictionary flexibility** — Works with PDBx/mmCIF dictionary or any CIF dictionary format; local files or URLs
- **Works out-of-the-box** — No pip dependencies beyond the standard library (HTTPS dictionary downloads use a bundled Mozilla CA file)
- **CI/CD friendly** — Exit codes (0 success, 1 errors) and JSON output with line/column positions

The validator performs comprehensive checks including:

- Item definition validation
- Mandatory item presence (category-aware)
- Enumeration value validation
- Data type validation (including regex patterns from dictionary)
- Range constraints (strictly allowed vs advisory)
- Parent/child category relationships
- Foreign key integrity
- Composite key validation
- Complex operation expression parsing
- Duplicate category and item detection (loop and frame format)

See [Validation Checks](#validation-checks) below for full details and [Error vs Warning Severity](#error-vs-warning-severity).

<br clear="all">

### Metadata completeness

<img align="right" width="220" src="https://raw.githubusercontent.com/PDBeurope/mmcif-validator/main/img/metadata_completeness.png" alt="Metadata completeness score and missing items">

The **metadata completeness** score (0–100%) reflects missing categories and items against method-aware mandatory lists (X-ray / EM / NMR from bundled lists), including an entity-source group where any one of several categories is sufficient, and deposition-mandatory items from the dictionary. JSON output includes a `metadata_completeness` object (`percentage`, `filled_count`, `total_count`, `method_detected`, `missing_categories`, `missing_items` with row/key and validation-error flags). Validation errors count as not filled. If the experimental method cannot be determined from the file, only common categories are used and the score is capped at 50%.

[![Metadata completeness demo](https://img.shields.io/badge/demo-metadata%20completeness-red?logo=youtube)](https://www.youtube.com/watch?v=li7ETeSA8FI)

<br clear="all">

### Command-line and library

- **`validate-mmcif` console script** — Available after `pip install pdbe-mmcif-validator`
- **Enhanced JSON output** — Precise character positions and column indices for programmatic error handling
- **Python API** — Import `validate()` or `ValidatorFactory` for use in pipelines and other tools (see [Library usage](#library-usage))
- **VS Code extension** — Same validation engine with real-time editor integration ([extension documentation](../README.md))

<br clear="all">

## Installation

```bash
pip install pdbe-mmcif-validator
```

### Prerequisites

- Python 3.7 or higher (uses only Python standard library, no pip packages required)
- Internet connection (optional) - Only needed if downloading dictionary from URL. Can use local dictionary file for offline use.
- CIF dictionary file or URL — Use the public PDBx/mmCIF dictionary (V50) unless you need the internal dictionary (V5). Any other CIF dictionary also works. See [Dictionaries](#dictionaries).

## Dictionaries

Most users should validate against the **public** PDBx/mmCIF dictionary (V50):

`https://mmcif.wwpdb.org/dictionaries/ascii/mmcif_pdbx_v50.dic`

Advanced users who need the **internal** dictionary (V5) can pass that URL instead:

`http://mmcif.pdb.org/dictionaries/ascii/mmcif_pdbx.dic`

The VS Code extension uses the public dictionary by default. To use the internal dictionary there, open **File → Preferences → Settings**, search for `mmcifValidator.dictionaryUrl`, and replace the value with the internal URL. Leave `mmcifValidator.dictionaryPath` empty. Details are in the [extension README](../README.md#which-dictionary).

## Usage

### Basic Usage

```bash
# Dictionary source can be a file path or URL (auto-detected)
# Works with PDBx/mmCIF dictionary or any CIF dictionary format
python validate_mmcif.py <dictionary.dic or URL> <mmcif_file.cif>
```

### Using Local Dictionary File

```bash
# Use PDBx/mmCIF dictionary
python validate_mmcif.py mmcif_pdbx_v5_next.dic 6qvt.cif

# Or use any CIF dictionary file
python validate_mmcif.py path/to/your/cif_dictionary.dic your_file.cif
```

### Using Dictionary from URL

```bash
# Public PDBx/mmCIF dictionary (V50) — use this unless you need the internal dictionary
python validate_mmcif.py --url https://mmcif.wwpdb.org/dictionaries/ascii/mmcif_pdbx_v50.dic 6qvt.cif

# Internal PDBx/mmCIF dictionary (V5), for advanced use
python validate_mmcif.py --url http://mmcif.pdb.org/dictionaries/ascii/mmcif_pdbx.dic 6qvt.cif

# Or use any CIF dictionary URL
python validate_mmcif.py --url https://example.com/path/to/your/dictionary.dic 6qvt.cif

# Or as positional argument (auto-detects URL)
python validate_mmcif.py https://mmcif.wwpdb.org/dictionaries/ascii/mmcif_pdbx_v50.dic 6qvt.cif
```

### Explicit Options

```bash
# Use local file
python validate_mmcif.py --file mmcif_pdbx_v5_next.dic 6qvt.cif

# Use the public dictionary URL (V50)
python validate_mmcif.py --url https://mmcif.wwpdb.org/dictionaries/ascii/mmcif_pdbx_v50.dic 6qvt.cif
```

### Help

```bash
python validate_mmcif.py --help
```

## Library usage

You can use the validator as a Python library (e.g. in prerelease pipelines or other tools) by importing and calling the same logic the CLI uses. The library raises exceptions instead of exiting, so callers can handle errors.

### Install

From the project (e.g. after cloning or from a wheel):

```bash
pip install -e /path/to/mmcif-validator/vscode-extension/python-script
# or from that directory:
pip install -e .
```

Or install from PyPI (when published):

```bash
pip install pdbe-mmcif-validator
```

When installed via pip, a `validate-mmcif` console script is also available:

```bash
validate-mmcif --file mmcif_pdbx_v5_next.dic file.cif
validate-mmcif --help
```

### Basic usage

```python
from pathlib import Path
from validate_mmcif import validate, ValidatorFactory, ValidationError
from validate_mmcif import DictionaryNotFoundError, CifNotFoundError, DownloadError

# Option 1: top-level function (recommended)
try:
    errors = validate(Path("mmcif_pdbx_v5_next.dic"), Path("file.cif"))
    for err in errors:
        print(err.line, err.item, err.message, err.severity)
    if not errors:
        print("Validation passed.")
except DictionaryNotFoundError as e:
    print("Dictionary not found:", e)
except CifNotFoundError as e:
    print("mmCIF file not found:", e)
except DownloadError as e:
    print("Download failed:", e)

# Option 2: factory (same behaviour)
errors = ValidatorFactory.validate(Path("dict.dic"), Path("file.cif"))
```

### Using a dictionary from a URL

Download the dictionary first, then validate:

```python
from pathlib import Path
from validate_mmcif import validate, download_dictionary, DownloadError

try:
    dict_path = download_dictionary("https://mmcif.wwpdb.org/dictionaries/ascii/mmcif_pdbx_v50.dic")
    errors = validate(dict_path, Path("file.cif"))
    # ... use errors ...
finally:
    if dict_path.exists():
        dict_path.unlink()  # clean up temp file
except DownloadError as e:
    print("Download failed:", e)
```

### Integrating with your logging

The module uses the standard `logging` logger `validate_mmcif`. Configure logging so library messages go to your logs:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
# or attach to your app's logger:
logging.getLogger("validate_mmcif").setLevel(logging.INFO)
```

### Exceptions

| Exception | When it is raised |
|-----------|-------------------|
| `DictionaryNotFoundError` | The dictionary path does not exist. |
| `CifNotFoundError` | The mmCIF file path does not exist. |
| `DownloadError` | Downloading the dictionary from a URL failed. |

All of these inherit from `MmCIFValidatorError`, so you can catch that for any validator error.

### Return value

`validate()` and `ValidatorFactory.validate()` return a list of `ValidationError` dataclass instances with:

- `line`, `item`, `message`, `severity` (`"error"` or `"warning"`)
- `column`, `start_char`, `end_char` (optional, for positioning)

## Output

The script outputs:
- Validation errors and warnings with line numbers
- JSON output for programmatic use (includes optional `metadata_completeness` when validation runs). The `metadata_completeness` object combines method-specific mandatory categories from the `completeness/` lists with deposition-mandatory items from the dictionary, and includes special handling for certain category groups (for example, entity-source categories from `entity_src_cat.list` are treated as satisfied when at least one of them is present).
- Exit code 0 for success, 1 for errors

Example output:
```
Parsing dictionary: mmcif_pdbx.dic
Loaded 6652 items from dictionary
Parsing mmCIF file: model.cif
Found 1124 items in mmCIF file
Validating...

Found 4 validation issue(s):

ERROR: Line 36, Item '_pdbx_database_status.recvd_initial_deposition_date'
  Value '20250601' does not match expected type 'yyyy-mm-dd'

ERROR: Line 1643, Item '_pdbx_struct_assembly_gen.oper_expression'
  Operation expression '1' references operation ID '1' which does not exist in '_pdbx_struct_oper_list.id'

WARNING: Line 1011, Item '_refine.ls_R_factor_obs'
  Out of advisory range: Value '0.350' is above advisory maximum '0.300'

ERROR: Line 1020, Item '_refine.ls_R_factor_obs'
  Value '1.250' is above maximum allowed value '1.000'
```

### JSON Output Format

The script outputs JSON at the end with the following structure:

```json
{
  "errors": [
    {
      "line": 1238,
      "item": "_refine_ls_shell.number_reflns_R_free",
      "message": "Out of advisory range: Value '0' is below minimum advised value '1'",
      "severity": "warning",
      "column": 5,
      "start_char": 43,
      "end_char": 44
    }
  ]
}
```

**Fields:**
- `line`: Line number (1-based) where the error occurs
- `item`: The item name (e.g., `_refine_ls_shell.number_reflns_R_free`)
- `message`: Human-readable error message
- `severity`: Either `"error"` or `"warning"`
- `column`: Global column index (0-based) within the row (for loop data) or `null` for non-loop items
- `start_char`: Character start position (0-based) within the line for precise highlighting, or `null` if not available
- `end_char`: Character end position (0-based) within the line for precise highlighting, or `null` if not available

The output may also include a **`metadata_completeness`** object (used by the VSCode extension): `percentage` (0–100), `filled_count`, `total_count`, `method_detected` (xray/em/nmr or null), `message` (e.g. when method is unknown), `missing_categories` (list of category names), and `missing_items` (list of `{ category, item, row_index?, row_key?, has_validation_error? }`). Items with a validation error are counted as not filled and have `has_validation_error: true`.

The `start_char` and `end_char` fields enable precise highlighting of the exact problematic value, even when the same value appears multiple times on a line.

## Validation Checks

The validator performs the following checks:

1. **Item Definition**: Verifies that items used in the mmCIF file are defined in the dictionary
2. **Mandatory Items**: Checks that all mandatory items are present (only for categories that exist in the file), including `_pdbx_item.mandatory_code yes` (required for PDB deposition) as well as `_item.mandatory_code yes`. Unfilled deposition-mandatory values (`?`, `.`, empty) are reported as errors.
3. **Enumeration Values**: Validates that item values match allowed enumerations (reported as errors)
   - Handles enumerations with only `_item_enumeration.value` (no detail field)
   - Handles enumerations with both `value` and `detail` fields
4. **Data Type Validation**: Validates that values match their expected data types:
   - **Regex patterns from dictionary** - Automatically validates any type code that has a regex pattern defined in `_item_type_list.construct` (e.g., `email`, `phone`, `orcid_id`, `pdb_id`, `fax`, etc.)
   - **Hardcoded validations** for common types:
     - Date formats: `yyyy-mm-dd`, `yyyy-mm-dd:hh:mm`, `yyyy-mm-dd:hh:mm-flex`
     - Numeric types: `int`, `positive_int`, `float`, `float-range`
     - Boolean type: `boolean`
5. **Range Validation**: Checks that numeric values fall within specified minimum/maximum ranges
   - **Strictly Allowed Boundary Conditions** (`_item_range`): Violations are reported as **errors**
   - **Advisory Boundary Conditions** (`_pdbx_item_range`): Violations are reported as **warnings** with "Out of advisory range:" prefix
6. **Parent/Child Category Validation**: 
   - Verifies that when a child category is present, its parent category is also present
   - Example: If `entity_src_nat` (child) is present, `entity` (parent) must also be present
7. **Foreign Key Integrity**: Validates that foreign key values in child items exist in their parent items
   - Example: `_entity_src_nat.entity_id` values must exist in `_entity.id`
8. **Composite Key Validation**: Validates that combinations of multiple child items together match corresponding combinations in parent categories
   - Example: In `pdbx_entity_poly_domain`, the combination of `begin_mon_id` + `begin_seq_num` must match a row in `entity_poly_seq` where `mon_id` + `num` appear together as a pair
   - Validates relationships where multiple items form a composite foreign key (identified by `link_group_id` in the dictionary)
   - **Special handling for label/auth field combinations**: Categories like `struct_conn`, `pdbx_struct_conn_angle`, `geom_*`, `atom_site_anisotrop`, and others have composite keys that include both label and auth fields. The validator intelligently handles these by:
     - First attempting validation using label fields (if complete)
     - Falling back to auth fields when label fields are incomplete (e.g., when `label_seq_id` is missing)
     - Using `label_atom_id` when `auth_atom_id` is not present in the file
     - This ensures atoms referenced in these categories are properly validated against `atom_site` even when some fields are missing
9. **Operation Expression Validation**: Validates `oper_expression` values that reference operation IDs
   - Parses complex operation expressions: `(1)`, `(1,2,5)`, `(1-4)`, `(1,2)(3,4)`, `(X0)(1-5,11-15)`
   - Validates that all referenced operation IDs exist in `_pdbx_struct_oper_list.id`
   - Example: If `oper_expression` is `(1-60)`, validates that operation IDs 1 through 60 all exist
10. **Category-aware validation**: Only checks mandatory items for categories that are actually present in the mmCIF file
11. **First data block only**: By default, only validates the first data block in files containing multiple data blocks (each starting with `data_`)
12. **Atom occupancy**: Sums `_atom_site.occupancy` over alternate locations of the same atom (model, author chain, residue number, insertion code, atom name). A **total occupancy greater than 1.0** is an **error**. An individual occupancy **below 0.1** is a **warning**. Missing occupancy (`?` / `.`) is skipped.
13. **Sequence–model mismatch**: Compares modeled polymer residues with `_entity_poly_seq`. Unmodelled sequence residues are not reported. A modeled residue that disagrees with the sequence is an **error**. Uses `_atom_site.label_seq_id` when present; otherwise a sliding window of residue types. Files with no `_entity_poly_seq` (deposition files holding the sequence only in `_entity_poly.pdbx_seq_one_letter_code`) are **out of scope** and skipped; a one-letter fallback is deliberately not attempted because `label_seq_id` in those files is often not registered to `_entity_poly`, so comparing on it produces hundreds of false mismatches per chain while missing the real one. See extension **CHANGELOG** `[0.1.97]`.

## Adding New Rule Groups

Additional cross-check rule groups are managed by the rule engine and registry under `rules/`.

### Steps

1. Create a new rule-group class in `rules/` (CIF categories in `rules/data/cross_checks.cif` are preferred for large imported families).
2. Add it to `RULE_GROUP_REGISTRY` in `rules/engine.py` with a unique ID.
3. Toggle it in `rules/rule_groups.json` as needed.

### Example

If your new rule group ID is `geometry_consistency`, your config can look like:

```json
{
  "enabled_rule_groups": [
    "imported_cross_checks",
    "geometry_consistency"
  ],
  "disabled_rule_groups": []
}
```

If `enabled_rule_groups` is omitted, all registered rule groups are enabled by default.

### Cross-check rule file

Imported cross-check families are stored in `rules/data/cross_checks.cif`. Each family is a `loop_` under a `_validator_rule_*` category. List-valued fields (keys, conditions, experiment selectors, allowed values) are child loops joined by `rule_id`. Messages and regular expressions are semicolon-delimited text. `ImportedCrossChecksRuleGroup` loads that file and rebuilds the in-memory rule documents the family runners execute.

Families:

- `_validator_rule_pairwise` — numeric comparison of two items
- `_validator_rule_date_order` — same-category date/datetime ordering (chronological constraints, currently `pdbx_database_status`)
- `_validator_rule_uniqueness` — duplicate detection for configured key columns within one category (e.g. `entity.id`). Composite keys use `_validator_rule_uniqueness_key`. Every dictionary category key (`_category_key.name`) is checked the same way; an explicit rule for the same items keeps its own message and is not reported twice. Missing key values (`?` / `.`) are skipped.
- `_validator_rule_value_threshold` — DepUI-style single-field thresholds (length or numeric, optional absolute value). Used for title lengths and EM defocus sanity checks.
- `_validator_rule_linked` — linked rows are paired by `cross`/`cross2`. Rules may set **`fallback`** to `single_row_if_key_missing`: if the key match finds no row, the target category has exactly one row, and that row’s join key is missing (`?` / `.` / blank / omitted), use the singleton target. Keys that are present and disagree are not joined. Used for `pdbx_diffrn_id` checks (e.g. `_reflns.number_obs` vs `_refine.ls_number_reflns_obs`) when refinement software omits the PDBx id. **`absolute`** `yes` compares absolute values. Optional **`also_source_item` / `also_target_item` / `also_operator`** require a second same-row numeric match before the rule fires (e.g. refine shell low equals overall low **and** shell high equals overall high)
- `_validator_rule_conditional_required` — rules may include `_validator_rule_skip_category` rows: when any listed category has at least one row, the rule is skipped (e.g. skip legacy `refine.pdbx_starting_model` when `pdbx_initial_refinement_model` is present)
- `_validator_rule_conditional_regex`
- `_validator_rule_conditional_enum`
- `_validator_rule_conditional_category_item`
- `_validator_rule_dictionary_enum`
- `_validator_rule_cross_reference` — `expt` is `all`, `coded` (with `code`), or a list of modes in `_validator_rule_cross_reference_expt`. Optional `_validator_rule_cross_reference_gate` rows limit a rule to source keys whose joined item matches a value. Polymer source checks use `_entity.src_method`: `man` → `entity_src_gen`, `nat` → `entity_src_nat`, `syn` → `pdbx_entity_src_syn`. A missing `src_method` skips that polymer. The matching source category is required even when the category is absent.
- `_validator_rule_make_mandatory` and `_validator_rule_one_of` — required items when any value is present, including subtype-gated rows
- `_validator_rule_procedural` — procedural checks selected by `kind`: wavelength vs protocol including empty list, accession format rules, conditional accession/source rules on `pdbx_initial_refinement_model`, sequence predicate warnings on `entity_poly.pdbx_seq_one_letter_code`, atom occupancy totals over 1.0 and occupancy below 0.1, sequence–model residue mismatches, collection date not after today, case-insensitive related-accession uniqueness, related-exp DOI whitelist/blacklist policy, and ORCID duplicate checks. Parameters and messages are in the CIF; the comparison code stays in Python. See extension **CHANGELOG** `[0.1.91]` and `[0.1.97]` for the full list.

### Maintaining cross-check rules

Add or change rules by editing `rules/data/cross_checks.cif`. **`ImportedCrossChecksRuleGroup`** in `rules/imported_cross_checks.py` loads it. After a rule change, regenerate the catalog with `python tools/generate_cross_check_rules_catalog.py` and add a matching runtime test under `testing/cif_files/`.

### Roadmap (cross-check families)

- **Date/time (in progress)**: `_validator_rule_date_order` covers same-row ordering on `_pdbx_database_status`. Next steps are more rows in that category (other date pairs) or additional categories such as `_database_PDB_rev` and `_audit_*` once row alignment rules are clear.
- **Uniqueness**: dictionary `_category_key.name` values are enforced for every category present in the file (single-item and composite keys). Explicit `_validator_rule_uniqueness` rows remain for custom messages (`entity`, `struct_asym`, `entity_poly`). Add further rows only when uniqueness is required for columns that are not the category key.
- **Taxonomy / source**: conditional or linked rules across `entity` / `entity_src_*` without external NCBI calls, unless you later bundle a taxonomy table.

## Error vs Warning Severity

The validator reports issues with different severity levels:

### Errors (Red Underline)
These are violations of mandatory constraints that must be fixed:

- **Missing Mandatory Items**: Required items that are missing from categories present in the file, including deposition-mandatory items (`_pdbx_item.mandatory_code yes`) and unfilled `?` / `.` values for those items
- **Enumeration Violations**: Values that don't match the controlled vocabulary/enumeration list
- **Data Type Mismatches**: Values that don't match their expected data type (e.g., invalid date format, non-numeric value for integer type)
- **Strictly Allowed Range Violations** (`_item_range`): Values outside the strictly allowed boundary conditions
- **Parent Category Missing**: Child categories present but their required parent categories are missing
- **Foreign Key Integrity Violations**: Foreign key values that don't exist in their parent items
- **Composite Key Violations**: Combinations of multiple child items that don't match corresponding combinations in parent categories (including label/auth field combinations)
- **Invalid Operation Expression References**: Operation expressions referencing operation IDs that don't exist
- **Total occupancy greater than 1.0**: Alternate locations of the same atom whose occupancies sum to more than 1.0
- **Sequence–model mismatch**: A modeled polymer residue whose type disagrees with `_entity_poly_seq`

### Warnings (Yellow Underline)
These are advisory issues that may indicate problems but are not strictly required:

- **Undefined Items**: Items used in the mmCIF file that are not defined in the dictionary (only for items not starting with `_`)
- **Advisory Range Violations** (`_pdbx_item_range`): Values outside the advisory boundary conditions (but within allowed range)
- **Low occupancy**: Individual `_atom_site.occupancy` values below 0.1

## Command-Line Options

- `--file, -f`: Path to local dictionary file (.dic)
- `--url, -u`: URL to download dictionary from
- Positional arguments: Dictionary source (auto-detects file path or URL) and mmCIF file

## Examples

```bash
# Validate with local dictionary
python validate_mmcif.py mmcif_pdbx_v5_next.dic 6qvt.cif

# Validate with the public dictionary (V50)
python validate_mmcif.py --url https://mmcif.wwpdb.org/dictionaries/ascii/mmcif_pdbx_v50.dic 6qvt.cif

# Validate with the internal dictionary (V5)
python validate_mmcif.py --url http://mmcif.pdb.org/dictionaries/ascii/mmcif_pdbx.dic 6qvt.cif

# Output to file
python validate_mmcif.py mmcif_pdbx_v5_next.dic 6qvt.cif > validation_results.txt
```

## Troubleshooting

### Dictionary file not found
- Check that the file path is correct
- Use absolute paths if relative paths don't work
- Or use the `--url` option to download from the internet

### Validation script errors
- Ensure Python 3.7+ is installed: `python --version`
- Check file paths are correct
- Verify dictionary file format is correct
- For large files, validation may take time. When using the VSCode extension, the validation timeout is configurable in settings (default 60 seconds, max 600); increase `mmcifValidator.validationTimeoutSeconds` if you see "Validation timed out".

### Python not found
- Make sure Python is in your PATH
- Or use the full path to your Python executable, e.g. `python3 validate_mmcif.py ...` or on Windows `C:\Python39\python.exe validate_mmcif.py ...`

## Limitations

- Dictionary parsing is simplified and may not handle all dictionary features
- Large dictionary files may take time to parse
- Some advanced validation rules may not be implemented yet
- **Note**: Some "missing mandatory item" errors may be false positives. In the mmCIF dictionary, items are often mandatory only when their parent category is present. The current implementation checks mandatory items only for categories that exist in the file, which should reduce false positives.
- **Note**: Some foreign key validation errors may be false positives if relationships are optional or conditional. The validator checks all defined parent/child relationships from `_pdbx_item_linked_group_list`.
- **Note**: For categories with both label and auth fields (like `struct_conn`), the validator will attempt to validate using label fields first, then fall back to auth fields if label fields are incomplete. This ensures proper validation even when some fields are missing (e.g., when `label_seq_id` is "." for non-polymer entities).
- Data type validation uses regex patterns from the dictionary when available. Types like `email`, `phone`, `orcid_id`, `pdb_id`, etc. are automatically validated if they have regex patterns defined in `_item_type_list.construct`. Types without regex patterns fall back to hardcoded validation (dates, int, positive_int, float, float-range, boolean) or are accepted without format validation.

## License

MIT

## Author

Deborah Harrus, Protein Data Bank in Europe (PDBe), EMBL-EBI

## Related

This script is part of the [PDBe mmCIF Validator](https://github.com/PDBeurope/mmcif-validator) project, which also includes a Visual Studio Code extension for real-time validation.

