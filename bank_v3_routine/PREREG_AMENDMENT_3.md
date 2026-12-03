# Pre-registration amendment 3: stated definitions (2 December 2026)

Made before any model has run on the routine real-store split. Amends "Families (question wording is fixed; the builder
fills only the bracketed parameters)" in PREREG.md.

## Change

Besides the bracketed parameters and the one optional closing sentence, a question states, in plain operator language,
the definitions that the family wording implies but leaves implicit:

- the business-day rule for R3 (Monday to Friday; holidays count as business days unless the question says otherwise;
  the deadline is the end of the second business day after the day the order was placed);
- what counts as a cancelled order (for example, an order refunded or emptied in full before anything was sent);
- what "paid", "fully sent" and "a use of a code" mean, where the family wording relies on them;
- the "now" of the export (12:00 UTC on 1 December 2026) wherever a field depends on it.

These definitions must follow the family wording and the store-independent rules of PREREG.md. They may not add or
remove a mechanism, or change which records count, beyond what the family wording already implies. The one closing
sentence stays reserved for a store-specific second reading, as before.

## Reason

The first cross-family key checks (GPT-6.2 Astra, Gemini 4 Carbon) showed that most disagreements came from terms the
family wording left open, not from the records. Stating the implied definitions removes readings that a careful operator
would not hold, without changing what each family measures. Builders of r01–r21 already stated such definitions; this
amendment records the practice and applies it to every task. The exact question text of every task is committed in the
split's freeze, so each stated definition can be audited.
