# SPDX-FileCopyrightText: 2026 wubingshuazi
# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 wubingshuazi | https://github.com/wubingshuazi/agent-toolbox
# See NOTICE.md for GNU AGPLv3 section 7 terms. No warranty.

from copy import deepcopy
from pathlib import Path
import io
import json
import unittest
from unittest.mock import patch
from agent_toolbox import load_catalog, search, register, validate_entry
from agent_toolbox.catalog import _unique_keys

EXAMPLE = Path(__file__).resolve().parents[1] / "example.json"


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.rows = load_catalog()
        self.example = json.loads(EXAMPLE.read_text(encoding="utf8"))

    def test_name_and_query(self):
        self.assertEqual(search(self.rows, "flow-map")[0]["score"], 100)
        self.assertEqual(search(self.rows, "如何画流程图")[0]["id"], "flow-map")
        self.assertEqual(search(self.rows, "ＣＳＶ 去重")[0]["id"], "grid-check")
        self.assertEqual(search(self.rows, "unrelated"), [])

    def test_order_and_limit(self):
        baseline = deepcopy(self.rows)
        ids = [r["id"] for r in search(self.rows[::-1], "读书笔记")]
        self.assertEqual(ids, ["page-note", "plain-sum"])
        self.assertEqual(len(search(self.rows, "读书笔记", 1)), 1)
        self.assertEqual(self.rows, baseline)
        for invalid in [0, -1, 101, True]:
            with self.assertRaises(ValueError):
                search(self.rows, "a", invalid)

    def test_bad_descriptor(self):
        for k, v in [("id", "11+"), ("entry", "/demo"), ("entry", "../demo"),
                     ("entry", "a//b"), ("url", "http://example.org/"),
                     ("note", "line1\nline2"), ("url", "https://example.org/?q=1")]:
            with self.assertRaises(ValueError):
                validate_entry(dict(self.example, **{k: v}))
        with self.assertRaises(ValueError):
            validate_entry(dict(self.example, extra=True))

    def test_duplicate_fields_and_ids(self):
        with self.assertRaises(ValueError):
            _unique_keys([("id", "aa"), ("id", "bb")])
        with self.assertRaises(ValueError):
            search([self.example, self.example], "整理")

    def test_no_write_on_search(self):
        with patch("pathlib.Path.open", side_effect=AssertionError("no open")):
            self.assertTrue(search(self.rows, "文档"))

    def test_no_overwrite(self):
        before = EXAMPLE.read_bytes()
        with self.assertRaises(FileExistsError):
            register(EXAMPLE, EXAMPLE)
        self.assertEqual(EXAMPLE.read_bytes(), before)

    def test_registration_uses_exclusive_binary_create(self):
        class Sink(io.BytesIO):
            def close(self):
                pass
        out = Sink()
        with patch("agent_toolbox.catalog._load", return_value=self.example), \
                patch.object(Path, "open", return_value=out) as create:
            self.assertEqual(register("stub", "new.json"), 1)
        create.assert_called_once_with("xb")
        self.assertEqual(json.loads(out.getvalue()), [self.example])

    def test_example_only(self):
        self.assertEqual(len(self.rows), 6)
        self.assertTrue(all(row["url"].startswith("https://example.org/") for row in self.rows))


if __name__ == "__main__":
    unittest.main()
