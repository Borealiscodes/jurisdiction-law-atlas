#!/usr/bin/env python3
"""
tests/test_atlas.py
Zero-dependency unittest suite verifying Iteration 1 macro-level atlas compilation,
SHA-256 determinism, cross-border edge integrity, and zero external network URLs.
"""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tools.build_atlas import build_all


class TestIteration1Atlas(unittest.TestCase):
    def test_iteration1_build_and_determinism(self) -> None:
        src = Path("data/jurisdictions.json")
        self.assertTrue(src.is_file(), "data/jurisdictions.json must exist")

        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            html_a = tmp_dir / "atlas_a.html"
            man_a = tmp_dir / "manifest_a.json"
            html_b = tmp_dir / "atlas_b.html"
            man_b = tmp_dir / "manifest_b.json"

            res_a = build_all(src, html_a, man_a)
            res_b = build_all(src, html_b, man_b)

            # 1. Deterministic SHA-256 root hash across repeated builds
            self.assertEqual(res_a.get("manifest_sha256"), res_b.get("manifest_sha256"))
            self.assertEqual(res_a.get("record_count"), 12)

            # 2. Verify all 4 Iteration 1 nexus jurisdictions exist
            data = json.loads(src.read_text(encoding="utf-8"))
            node_ids = {n.get("id") for n in data.get("nodes", [])}
            self.assertEqual(node_ids, {"US-CT", "CA-FED", "US-DC", "UK-GB"})

            # 3. Verify every edge references valid nodes
            for edge in data.get("edges", []):
                self.assertIn(edge.get("from"), node_ids)
                self.assertIn(edge.get("to"), node_ids)

            # 4. Verify offline HTML contains disclaimer and zero external http/https fetches
            rendered = html_a.read_text(encoding="utf-8")
            self.assertIn("NOT LEGAL ADVICE", rendered)
            self.assertNotIn("https://", rendered)
            self.assertNotIn("http://", rendered)


if __name__ == "__main__":
    unittest.main()
