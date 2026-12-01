#!/usr/bin/env python3
"""Regression tests for DepUI checks newly ported into mmcif-validator.

Run from the repository root:
  python testing/test_depui_ported_checks.py
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_DIR = REPO_ROOT / "vscode-extension" / "python-script"
sys.path.insert(0, str(SCRIPT_DIR))

from cif_parser import MmCIFParser  # noqa: E402
from rules.imported_cross_checks import ImportedCrossChecksRuleGroup  # noqa: E402

CIF_DIR = Path(__file__).resolve().parent / "cif_files"


def all_errors(cif_name: str):
    parser = MmCIFParser(CIF_DIR / cif_name)
    parser.parse()
    return ImportedCrossChecksRuleGroup().run(parser)


class DepuiPortedChecksTests(unittest.TestCase):
    def test_title_too_short_is_error(self):
        errs = [
            e for e in all_errors("test_value_threshold_title_too_short.cif")
            if e.item == "_struct.title" and "more descriptive title" in e.message
        ]
        self.assertTrue(any(e.severity == "error" for e in errs), errs)

    def test_negative_defocus_is_error(self):
        errs = [
            e for e in all_errors("test_value_threshold_defocus_negative.cif")
            if e.item == "_em_imaging.nominal_defocus_min"
            and "Negative defocus" in e.message
        ]
        self.assertEqual(len(errs), 1, errs)
        self.assertEqual(errs[0].severity, "error")

    def test_future_collection_date_is_warning(self):
        errs = [
            e for e in all_errors("test_date_not_after_today_invalid.cif")
            if e.item == "_diffrn_detector.pdbx_collection_date"
        ]
        self.assertEqual(len(errs), 1, errs)
        self.assertEqual(errs[0].severity, "warning")

    def test_related_accession_duplicate_case_insensitive(self):
        errs = [
            e for e in all_errors("test_related_accession_duplicate.cif")
            if e.item == "_pdbx_database_related.db_id"
            and "Duplicate Accession ID" in e.message
        ]
        self.assertEqual(len(errs), 2, errs)

    def test_related_exp_doi_blacklist_is_error(self):
        errs = [
            e for e in all_errors("test_related_exp_doi_blacklist.cif")
            if e.item == "_pdbx_related_exp_data_set.data_reference"
        ]
        self.assertEqual(len(errs), 1, errs)
        self.assertEqual(errs[0].severity, "error")

    def test_related_exp_doi_whitelist_ok(self):
        errs = [
            e for e in all_errors("test_related_exp_doi_whitelist_ok.cif")
            if e.item == "_pdbx_related_exp_data_set.data_reference"
        ]
        self.assertEqual(errs, [])

    def test_orcid_duplicates_are_errors(self):
        errs = [
            e for e in all_errors("test_orcid_duplicates_invalid.cif")
            if e.item == "_audit_author.identifier_ORCID"
        ]
        self.assertEqual(len(errs), 2, errs)
        self.assertTrue(all(e.severity == "error" for e in errs))


if __name__ == "__main__":
    unittest.main()
