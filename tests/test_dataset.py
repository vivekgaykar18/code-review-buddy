import unittest
from pathlib import Path

from review_buddy.baseline import rule_label
from review_buddy.dataset import LABELS, build_dataframe
from review_buddy.features import structural_features
from review_buddy.split import grouped_holdout


class DatasetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.frame = build_dataframe()

    def test_each_label_has_the_same_count(self):
        self.assertEqual(len(self.frame), 288)
        self.assertEqual(set(self.frame["label"]), set(LABELS))
        self.assertEqual(int(self.frame.groupby("label").size().min()), 48)
        self.assertEqual(int(self.frame.groupby("label")["family"].nunique().min()), 12)

    def test_holdout_keeps_families_together(self):
        train, test = grouped_holdout(self.frame)
        self.assertTrue(set(train["family"]).isdisjoint(set(test["family"])))
        self.assertEqual(set(train["label"]), set(LABELS))
        self.assertEqual(set(test["label"]), set(LABELS))
        self.assertGreater(len(test), 0)

    def test_category_signals_match_the_rules(self):
        frame = self.frame
        deep = frame.loc[frame["family"] == "deep_grades", "code"].iloc[0]
        self.assertGreaterEqual(structural_features(deep)["max_nesting"], 6)
        long_line = frame.loc[frame["family"] == "long_message", "code"].iloc[0]
        self.assertGreaterEqual(structural_features(long_line)["max_line_len"], 100)
        invoice = frame.loc[frame["family"] == "magic_invoice", "code"].iloc[0]
        self.assertGreaterEqual(structural_features(invoice)["n_magic_numbers"], 6)
        camel = frame.loc[frame["family"] == "average_loop_camel", "code"].iloc[0]
        self.assertGreaterEqual(structural_features(camel)["camel_case_ratio"], 0.4)
        cryptic = frame.loc[frame["family"] == "count_equals_cryptic", "code"].iloc[0]
        facts = structural_features(cryptic)
        self.assertLessEqual(facts["mean_ident_len"], 2.5)
        self.assertGreaterEqual(facts["short_ident_ratio"], 0.6)
        broken = frame.loc[frame["family"] == "missing_colon_def", "code"].iloc[0]
        self.assertEqual(structural_features(broken)["parses"], 0)
        self.assertEqual(rule_label(broken), "syntax")
        self.assertEqual(rule_label(camel), "naming")

    def test_demo_files_are_not_training_rows(self):
        known = set(self.frame["code"].str.strip())
        examples = Path(__file__).resolve().parents[1] / "examples"
        found = list(examples.glob("*.py"))
        self.assertGreaterEqual(len(found), 6)
        for path in found:
            self.assertNotIn(path.read_text(encoding="utf-8").strip(), known)


if __name__ == "__main__":
    unittest.main()
