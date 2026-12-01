#!/usr/bin/env python3
"""DAOTHER-11119: overall vs highest-shell resolution range linked checks.

Run from the repository root:
  python testing/test_shell_vs_overall_resolution.py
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
COLLECTION_MSG = "Highest resolution shell low limit matches the overall data collection low limit"
REFINE_MSG = "Shell resolution range matches the overall refined resolution range"


def linked_errors(cif_name: str):
    parser = MmCIFParser(CIF_DIR / cif_name)
    parser.parse()
    return ImportedCrossChecksRuleGroup()._run_linked(parser, {})


class ShellVsOverallResolutionTests(unittest.TestCase):
    def test_identical_ranges_are_errors(self):
        errs = linked_errors(
            "test_cross_check_linked_shell_low_matches_overall_invalid.cif"
        )
        collection = [
            e for e in errs if e.item == "_reflns_shell.d_res_low" and COLLECTION_MSG in e.message
        ]
        refine_low = [
            e for e in errs if e.item == "_refine_ls_shell.d_res_low" and REFINE_MSG in e.message
        ]
        refine_high = [
            e for e in errs if e.item == "_refine_ls_shell.d_res_high" and REFINE_MSG in e.message
        ]
        self.assertEqual(len(collection), 1, errs)
        self.assertEqual(collection[0].severity, "error")
        self.assertEqual(len(refine_low), 1, errs)
        self.assertEqual(len(refine_high), 1, errs)

    def test_narrow_highest_shell_is_allowed(self):
        errs = linked_errors(
            "test_cross_check_linked_shell_low_matches_overall_valid.cif"
        )
        self.assertEqual(
            [e for e in errs if COLLECTION_MSG in e.message or REFINE_MSG in e.message],
            [],
        )

    def test_lowest_refine_bin_only_matching_low_is_allowed(self):
        errs = linked_errors("test_cross_check_linked_refine_shell_lowest_bin_ok.cif")
        self.assertEqual([e for e in errs if REFINE_MSG in e.message], [])


if __name__ == "__main__":
    unittest.main()
