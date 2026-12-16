"""Run with python test_report.py. No API key, network or dependencies required."""
import csv
import sqlite3
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent


class HistoryReport(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.execute("""CREATE TABLE deals (
            type TEXT NOT NULL, profit_cents INTEGER NOT NULL,
            commission_cents INTEGER NOT NULL, swap_cents INTEGER NOT NULL,
            fee_cents INTEGER NOT NULL)""")
        with (HERE / "deals.csv").open(newline="", encoding="utf-8") as file:
            rows = csv.reader(file)
            fields = next(rows)
            self.assertEqual(fields, [r[1] for r in self.db.execute("PRAGMA table_info(deals)")])
            self.db.executemany("INSERT INTO deals VALUES (?,?,?,?,?)", rows)

    def report(self):
        return self.db.execute((HERE / "report.sql").read_text(encoding="utf-8")).fetchall()

    def test_signed_costs(self):
        self.assertEqual(self.report(), [("trades", 2, 1140), ("other", 2, 105000)])

    def test_withdrawal_does_not_change_trades(self):
        self.db.execute("INSERT INTO deals VALUES ('BALANCE', -2500, 0, 0, 0)")
        self.assertEqual(self.report(), [("trades", 2, 1140), ("other", 3, 102500)])

    def test_rebate_keeps_its_sign(self):
        self.db.execute("UPDATE deals SET commission_cents = 10 WHERE type = 'BUY'")
        self.assertEqual(self.report()[0], ("trades", 2, 1190))


if __name__ == "__main__":
    unittest.main()
