import unittest

from check_results import verify_summary_order

TABLE = '''# Results

## Pro

| Model | Successful | Failed | Not Attempted |
|---|---:|---:|---:|
{rows}

## Heavy

| Model | Successful | Failed | Not Attempted |
|---|---:|---:|---:|
| Grok | 2 | 0 | 0 |
'''


def table(*rows):
    return TABLE.format(rows='\n'.join(f'| {m} | {s} | 0 | 0 |' for m, s in rows))


class SummaryOrder(unittest.TestCase):
    def test_sorted_by_passes_then_name(self):
        verify_summary_order(table(('Sol 6.2', 9), ('Grok', 5), ('Hydrogen', 0), ('inky', 0), ('Muse Spark 1.3', 0)))

    def test_fewer_passes_above_more_fails(self):
        with self.assertRaisesRegex(ValueError, 'Pro summary is not sorted'):
            verify_summary_order(table(('Grok', 5), ('Sol 6.2', 9)))

    def test_tie_broken_alphabetically_ignoring_case(self):
        with self.assertRaisesRegex(ValueError, 'Pro summary is not sorted'):
            verify_summary_order(table(('inky', 0), ('Hydrogen', 0)))
        with self.assertRaisesRegex(ValueError, 'Pro summary is not sorted'):
            verify_summary_order(table(('Muse Spark 1.3', 0), ('inky', 0)))


if __name__ == '__main__':
    unittest.main()
