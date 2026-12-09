import csv
import json
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from revised_scores import grade_digest, package_info, verify


def write(path,rows,fields):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fields);w.writeheader();w.writerows(rows)


class RevisedScores(unittest.TestCase):
    def setUp(self):
        self.tmp=TemporaryDirectory(dir=Path(__file__).resolve().parent)
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name);r=self.root
        for p in ('scoring','docs/history','cards/frontier','extra/frontier/pkg'):(r/p).mkdir(parents=True)
        self.pkg=r/'extra/frontier/pkg/example.md'
        (r/'cards/frontier/example.md').write_text('[Full card](../../extra/frontier/pkg/example.md)\n')
        ident=self.pkg.with_suffix('.identity.json')
        self.pkg.with_suffix('.base').mkdir()
        starter_sha=sha256(b'').hexdigest()
        def revision(n):
            self.pkg.write_text(f'---\nslot: example\nrevision: {n}\nbase: '+str(n)*40+'\nbase_files_sha256: '+starter_sha+'\ncases_sha256: '+'f'*64+'\n---\nTask\n')
            ident.write_text(json.dumps(dict(revision=n,problem_key='synthetic',language='generic')))
            return package_info(r,'Frontier','example')['exact_pin']
        self.old=revision(1);self.new=revision(2)
        row=dict(tier='Frontier',card='example',previous_revision=1,previous_pin=self.old,
                 previous_scoreboard_commit='a'*40,previous_grades_sha256=grade_digest({'Test model':'pass'}),revision=2,exact_pin=self.new,base_files_sha256=starter_sha)
        write(r/'scoring/score-revisions.csv',[row],row.keys())
        row=dict(tier='Frontier',card='example',model='Test model',revision=1,exact_pin=self.old,
                 outcome='pass',scoreboard_commit='a'*40,evidence_sha256='')
        write(r/'docs/history/card-revisions.csv',[row],row.keys())
        self.board={('Frontier','example'):{'Test model':''}}
        self.receipt=dict(tier='Frontier',card='example',model='Test model',exact_pin=self.new,
                          outcome='pass',evidence_sha256='c'*64,reason='test receipt')
        write(r/'docs/history/first-attempt-rulings.csv', [], self.receipt.keys())

    def check(self,rows):
        write(self.root/'scoring/first-attempt-rulings.csv',rows,self.receipt.keys())
        verify(self.root,self.board)

    def test_historical_grade_cannot_be_silently_deleted(self):
        archive=self.root/'docs/history/card-revisions.csv'
        archive.write_text(archive.read_text().splitlines()[0]+'\n')
        with self.assertRaisesRegex(ValueError,'archived snapshot'):self.check([])

    def test_historical_ruling_requires_matching_pin_outcome_and_digest(self):
        path = self.root / 'docs/history/first-attempt-rulings.csv'
        archive = self.root / 'docs/history/card-revisions.csv'
        receipt = dict(self.receipt, exact_pin=self.old)
        with archive.open(newline='') as stream:
            archived = next(csv.DictReader(stream))
        archived['evidence_sha256'] = receipt['evidence_sha256']
        write(archive, [archived], archived.keys())
        write(path, [receipt], receipt.keys())
        self.check([])
        for change in ({'exact_pin':self.new}, {'outcome':'fail'}, {'evidence_sha256':'d' * 64}):
            with self.subTest(change=change):
                write(path, [dict(receipt, **change)], receipt.keys())
                with self.assertRaisesRegex(ValueError, 'Historical ruling'):
                    self.check([])
        write(path, [receipt, receipt], receipt.keys())
        with self.assertRaisesRegex(ValueError, 'Historical ruling'):
            self.check([])

    def test_late_original_is_archived_without_current_grade(self):
        archive=self.root/'docs/history/card-revisions.csv'
        with archive.open('a') as f:
            csv.writer(f).writerow(['Frontier','example','Late model',1,self.old,'fail','','d'*64])
        self.check([])

    def test_blank_pending_is_valid(self):
        self.check([])

    def test_current_receipt_is_valid(self):
        self.board['Frontier','example']['Test model']='pass'
        self.check([self.receipt])

    def test_stale_same_outcome_is_rejected(self):
        self.board['Frontier','example']['Test model']='pass'
        with self.assertRaisesRegex(ValueError,'Wrong or duplicate'):self.check([dict(self.receipt,exact_pin=self.old)])

    def test_missing_receipt_is_rejected(self):
        self.board['Frontier','example']['Test model']='pass'
        with self.assertRaisesRegex(ValueError,'matching first-attempt evidence'):self.check([])

    def test_duplicate_receipt_is_rejected(self):
        self.board['Frontier','example']['Test model']='pass'
        with self.assertRaisesRegex(ValueError,'Wrong or duplicate'):self.check([self.receipt,self.receipt])

    def test_empty_hash_is_rejected(self):
        self.board['Frontier','example']['Test model']='pass'
        with self.assertRaisesRegex(ValueError,'Wrong or duplicate'):self.check([dict(self.receipt,evidence_sha256='')])

    def test_grade_outcome_disagreement_is_rejected(self):
        self.board['Frontier','example']['Test model']='fail'
        with self.assertRaisesRegex(ValueError,'matching first-attempt evidence'):self.check([self.receipt])

    def test_modified_starter_is_rejected(self):
        (self.pkg.with_suffix('.base')/'unexpected').write_text('changed')
        with self.assertRaisesRegex(ValueError,'Starter files differ'):self.check([])

    def test_modified_brief_is_rejected(self):
        with self.pkg.open('a') as f:f.write('different task\n')
        with self.assertRaisesRegex(ValueError,'differs from active'):self.check([])

    def test_extra_keeps_grades_on_its_exact_pin(self):
        grade=dict(tier='Frontier',card='example',model='Test model',revision=2,exact_pin=self.new,
                   outcome='pass',scoreboard_commit='b'*40,evidence_sha256='c'*64,reason='left the roster')
        placement=dict(grade,tier='Pro',model='Placement model',scoreboard_commit='',outcome='fail')
        credit=dict(tier='Frontier',card='example',model='Test model',exact_pin=self.new,outcome='pass')
        history=self.root/'docs/history/extra-grades.csv'
        credits=self.root/'docs/history/extra-attributions.csv'
        write(history,[grade,placement],grade.keys())
        write(credits,[credit],credit.keys())
        with self.assertRaisesRegex(ValueError,'Invalid extra grade history'):self.check([])
        (self.root/'cards/frontier/example.md').unlink();self.board={}
        self.check([])
        for change in ({'exact_pin':self.old},{'revision':1},{'evidence_sha256':''},{'reason':''}):
            with self.subTest(change=change):
                write(history,[dict(grade,**change),placement],grade.keys())
                with self.assertRaisesRegex(ValueError,'Invalid extra grade history'):self.check([])
        write(history,[grade,placement],grade.keys())
        write(credits,[],credit.keys())
        with self.assertRaisesRegex(ValueError,'missing attribution'):self.check([])
        write(credits,[dict(credit,outcome='fail')],credit.keys())
        with self.assertRaisesRegex(ValueError,'differs from its published grade'):self.check([])


if __name__=='__main__':unittest.main()
