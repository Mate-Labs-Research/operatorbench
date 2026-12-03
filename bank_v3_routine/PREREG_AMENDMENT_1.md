# Amendment 1 to PREREG.md (2 December 2026, before any store was drawn)

Rule 3 of "Eligible stores" excluded stores "referenced anywhere in mining/ or questions/". Taken literally it excludes
all 668 stores, because network-wide profile tables in mining/ (for example store size and tax profiles) list every
connected store. The first run of draw.py therefore drew no store; no store, task or model output was seen.

Rule 3 now reads: the store was not a mining candidate and not the subject of a built task, meaning its merchant_id
does not appear as a "merchant_id" value in any JSON file under mining/ or questions/ (candidate lists, candidate.json
and meta.json). That is 145 stores. Everything else in PREREG.md is unchanged, including the seed, which is still
derived from the bytes of PREREG.md.

PREREG.md sha256: 19f46493ef7857075b85ebd8860cb6705a745a3814d723834a5d518905d085e9
