import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_results import verify_attributions
from revised_scores import package_identity


class ModelAttributions(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory(dir=Path(__file__).resolve().parent)
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        (self.root / 'scoring').mkdir()
        self.pkg = self.root / 'extra/flash/port/library/csharp/sequence.md'
        self.pkg.parent.mkdir(parents=True)
        self.pkg.write_text('---\nslot: port-sequence\nbase: a\nrevision: 1\ncases_sha256: b\n---\nTask\n')
        self.pkg.with_suffix('.identity.json').write_text(json.dumps({
            'language': 'csharp', 'problem_key': 'library:sequence', 'revision': 1,
        }))
        _, pin = package_identity(self.pkg)
        self.scores = {('Flash', 'port-sequence'): {'Model': 'pass'}}
        self.row = dict(tier='Flash', card='port-sequence', model='Model', exact_pin=pin,
                        outcome='pass', job='request-1', source_sha256=json.dumps({'s.cs': '1' * 64}),
                        submission_sha256='2' * 64, runtime_evidence_sha256='3' * 64,
                        proof_index_sha256='4' * 64, native_sha256='5' * 64, grade_sha256='6' * 64)

    def verify(self, rows):
        with (self.root / 'scoring/accepted-model-attributions.csv').open('w', newline='') as f:
            writer = csv.DictWriter(f, self.row)
            writer.writeheader()
            writer.writerows(rows)
        verify_attributions(self.root, self.scores)

    def test_slot_is_read_from_package(self):
        self.verify([self.row])
        self.verify([dict(self.row, source_sha256=json.dumps('1' * 64))])

    def test_stale_pin_with_unchanged_score(self):
        self.pkg.write_text(self.pkg.read_text().replace('Task', 'A revised task'))
        with self.assertRaisesRegex(ValueError, 'current package'):
            self.verify([self.row])

    def test_unproven_mark_and_stale_approval(self):
        with self.assertRaisesRegex(ValueError, 'missing model attribution'):
            self.verify([])
        with self.assertRaisesRegex(ValueError, 'unmatched'):
            self.verify([dict(self.row, outcome='fail')])
        self.scores['Flash', 'port-sequence']['Model'] = ''
        with self.assertRaisesRegex(ValueError, 'unmatched'):
            self.verify([self.row])

    def test_duplicate_or_incomplete_proof(self):
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            self.verify([self.row, self.row])
        with self.assertRaisesRegex(ValueError, 'proof reference'):
            self.verify([dict(self.row, runtime_evidence_sha256='')])

    def test_terminal_without_source(self):
        row = dict(self.row, source_sha256='{}', submission_sha256='', native_sha256='')
        with self.assertRaisesRegex(ValueError, 'source list'):
            self.verify([row])
        self.scores['Flash', 'port-sequence']['Model'] = 'fail'
        self.verify([dict(row, outcome='fail')])

    def test_withdrawn_grade_cannot_return_from_archive(self):
        self.scores['Flash', 'port-sequence'] = {'Grok': 'fail'}
        archive = self.root / 'docs/history/model-attribution.csv'
        archive.parent.mkdir(parents=True)
        with archive.open('w', newline='') as f:
            writer = csv.DictWriter(f, ['tier', 'card', 'model', 'exact_pin', 'previous_outcome'])
            writer.writeheader()
            writer.writerow(dict(tier='Flash', card='port-sequence', model='Grok',
                                 exact_pin=self.row['exact_pin'], previous_outcome='fail'))
        self.verify([])
        with (self.root / 'docs/history/withdrawn-grades.csv').open('w', newline='') as f:
            writer = csv.DictWriter(f, ['tier', 'card', 'model', 'exact_pin', 'previous_outcome'])
            writer.writeheader()
            writer.writerow(dict(tier='Flash', card='port-sequence', model='Grok',
                                 exact_pin=self.row['exact_pin'], previous_outcome='fail'))
        with self.assertRaisesRegex(ValueError, 'Withdrawn grade republished'):
            self.verify([])
        self.verify([dict(self.row, model='Grok', outcome='fail')])


if __name__ == '__main__':
    unittest.main()
