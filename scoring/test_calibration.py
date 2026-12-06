import unittest

from calibration import FLASH_MODELS, PRO_PEERS, classify as classify_rows


def classify(rows, **kwargs):
    observations = {model: dict({'protocol': 'blind-r1', 'card_pin': 'card-r1'}, **row)
                    for model, row in rows.items()}
    return classify_rows(observations, protocol='blind-r1', card_pin='card-r1', **kwargs)


class CalibrationTest(unittest.TestCase):
    def test_flash_requires_five_timed_first_passes_and_promptness_review(self):
        rows = {model: dict(status='pass', attempts=1, elapsed_seconds=22) for model in FLASH_MODELS}
        self.assertIsNone(classify(rows))
        self.assertEqual(classify(rows, promptness_review='prompt-first-solves'), 'flash')
        for change in ({'attempts': 2}, {'status': 'infra'}, {'elapsed_seconds': None}, {'protocol': 'second-run'}, {'card_pin': 'other-card'}):
            with self.subTest(change=change):
                revised = dict(rows, luna=dict(rows['luna'], **change))
                self.assertIsNone(classify(revised, promptness_review='prompt-first-solves'))

    def test_pro_requires_a_genuine_inky_miss_and_all_required_peers(self):
        rows = {model: dict(status='pass', attempts=1) for model in PRO_PEERS}
        rows['inky'] = dict(status='model_miss', attempts=1)
        self.assertEqual(classify(rows), 'pro')
        self.assertIsNone(classify(dict(rows, terra=dict(status='unknown'), haiku=dict(status='pass'), luna=dict(status='pass'))))
        for unresolved in ('unknown', 'infra', 'timeout'):
            self.assertIsNone(classify(dict(rows, inky=dict(status=unresolved))))
        self.assertIsNone(classify(dict(rows, sonnet=dict(status='model_miss'))))
        self.assertIsNone(classify(dict(rows, sonnet=dict(status='model_miss', attempts=1), **{'inky-pro': dict(status='pass', attempts=1)})))
        self.assertIsNone(classify(dict(rows, terra=dict(status='pass', attempts=2))))
