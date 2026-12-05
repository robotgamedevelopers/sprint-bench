# rust2/table-scalars, revision 6

## Root cause

Revision 5 had already fixed the brief. It names each refusal by its specification name
(`invalid_value` for a write outside a declared range, §22.2; `out_of_range` for a read outside
it, §4; `kind_mismatch`; `message_form_as_file` and `newer_form` for the form byte;
`wire_damaged` for framing). It also requires a reader to skip a well-framed undeclared integer
field and keep reading the known fields after it, and it no longer names a referee file that is
absent at BASE. The revision 5 private ledger still had gaps:

- every undeclared field it held came first, last or alone in the body. None sat between two
  known fields, so a reader that refused or lost an undeclared field in the middle of a body
  passed;
- an unsigned field stored at a wider unsigned kind, and a signed field stored at an unsigned
  kind, were never scored. A reader that skipped the width check on the unsigned side passed;
- references out of first-use order, one field written twice in a body, a byte left between
  the terminator and the id table, a body with no terminator, a payload cut short in a known or
  an undeclared field, kind 37, and an id the body never uses at the end of the table were not
  scored. A reader without the first-use-order check passed.

## The fix

The private ledger gains 21 rows on top of revision 5's 131 (152 in all):

- seven decodes with undeclared integer fields (signed and unsigned, one to eight bytes) between
  known fields, in several writer orders, with stored kinds that are widened and kinds at their
  declared width, plus combinations with an undeclared field first and last;
- four `kind_mismatch` reads: the unsigned field at two wider unsigned kinds (one of them after a
  valid field), and two signed fields stored at unsigned kinds;
- eight `wire_damaged` reads, one for each framing fault listed above;
- one fresh record one step inside every bound, encoded and decoded.

The card's front matter pins the new ledger digest and raises the revision to 6. The brief body,
the driver and the line bridge are unchanged from revision 5.

## Results voided

Every result recorded on revisions 1 to 5 of this card.

## Proof

Receipts in `perfection/receipts/rust2/table-scalars/` are on revision 6.
