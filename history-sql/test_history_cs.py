"""Run with python test_history_cs.py. Needs Python 3 and the .NET 10 SDK."""
from pathlib import Path
import csv
import json
import random
import sqlite3
import subprocess
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
SAMPLE = (HERE / 'deals.csv').read_text(encoding='utf-8')
HEADER = SAMPLE.splitlines()[0]
QUERY = (HERE / 'report.sql').read_text(encoding='utf-8')


class AccountHistory(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.folder = Path(temp.name)
        subprocess.run(['dotnet', 'build', 'History.cs', '-o', str(cls.folder)],
                       cwd=HERE, check=True)

    def cli(self, contents):
        path = self.folder / "fixture.csv"
        path.write_text(contents, encoding='utf-8')
        return subprocess.run(['dotnet', str(self.folder / 'History.dll'), str(path)],
                              capture_output=True, text=True, timeout=15)

    def compare(self, contents):
        rows = list(csv.reader(contents.splitlines()))[1:]
        db = sqlite3.connect(':memory:')
        try:
            db.execute('CREATE TABLE deals(type TEXT, profit_cents INTEGER, commission_cents INTEGER, swap_cents INTEGER, fee_cents INTEGER)')
            db.executemany('INSERT INTO deals VALUES(?,?,?,?,?)', rows)
            expected = {key: (n, value) for key, n, value in db.execute(QUERY)}
        finally:
            db.close()
        result = self.cli(contents)
        self.assertEqual(0, result.returncode, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(expected.get('trades', (0, 0)), (data['trade_rows'], data['trade_net_cents']))
        self.assertEqual(expected.get('other', (0, 0)), (data['other_rows'], data['other_cents']))
        self.assertEqual(data['trade_gross_cents'] + data['signed_trade_charges_cents'], data['trade_net_cents'])
        self.assertEqual(data['total_cents'], sum(value for _, value in expected.values()))
        return data

    def test_published_example(self):
        data = self.compare(SAMPLE)
        self.assertEqual((1250, -110, 1140, 105000, 106140),
                         tuple(data[k] for k in ('trade_gross_cents','signed_trade_charges_cents','trade_net_cents','other_cents','total_cents')))

    def test_signed_charges_and_mixed_records(self):
        rng = random.Random(1903)
        for types in [('BUY',), ('CREDIT',), ('BUY','SELL','BALANCE','CREDIT','CORRECTION')]:
            for size in (1, 8, 63, 512):
                rows = [rng.choice(types) + ',' + ','.join(str(rng.randint(-2500, 2500)) for _ in range(4)) for _ in range(size)]
                self.compare('\n'.join([HEADER] + rows))

    def test_invalid_input_never_outputs_a_partial_total(self):
        for body in ['', HEADER, 'wrong\nBUY,1,1,1,1', SAMPLE.rstrip()+'\nBUY,,0,0,0',
                     HEADER+'\nSELL,0,0,0', HEADER+'\nBUY,0.5,0,0,0',
                     HEADER+'\n,0,0,0,0', HEADER+'\nSELL,9223372036854775807,1,0,0']:
            result = self.cli(body)
            self.assertNotEqual(0, result.returncode)
            self.assertFalse(result.stdout.strip())


if __name__ == '__main__':
    unittest.main()
