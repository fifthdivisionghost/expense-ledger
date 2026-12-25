import os
import tempfile
import unittest

import ledger


class LedgerTests(unittest.TestCase):
    def test_make_entry(self):
        self.assertEqual(ledger.make_entry(" Food ", "12.5", " tea "), ("food", 12.5, "tea"))

    def test_rejects_bad_entries(self):
        for args in (("", "5"), ("food", "abc"), ("food", "0"), ("food", "-1"),
                     ("food", "nan"), ("food", "inf"), ("a|b", "5"), ("food", "5", "x|y")):
            with self.subTest(args=args), self.assertRaises(ledger.LedgerError):
                ledger.make_entry(*args)

    def test_round_trip_and_bad_lines(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "l.txt")
            self.assertEqual(ledger.load(path), ([], []))
            ledger.append(path, ("food", 10.0, "tea"))
            with open(path, "a") as file:
                file.write("broken line\n\n")
            ledger.append(path, ("travel", 5.5, ""))
            self.assertEqual(ledger.load(path),
                             ([("food", 10.0, "tea"), ("travel", 5.5, "")], [2]))

    def test_totals_and_report(self):
        entries = [("food", 10, ""), ("rent", 70, ""), ("food", 20, "")]
        self.assertEqual(ledger.totals(entries), [("rent", 70), ("food", 30)])
        self.assertIn("70%", ledger.report(entries))
        self.assertIn("100.00", ledger.report(entries))


if __name__ == "__main__":
    unittest.main()
