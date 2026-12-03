# Commitments

Each split's question, records and key are committed under salted SHA-256 before any evaluated run. The five
original splits (frozen 3 December 2026) carry RFC 3161 tokens from DigiCert and Sectigo dated 3 December,
20:10 UTC; the two splits added on 4 December (the 7-task hardened final split, `real_store_hard_split.json`,
and the 47-task marketing expansion, `real_marketing_expansion.json`) carry tokens dated 4 December, 14:10 UTC,
seconds after the hardened split's freeze and about two hours after the expansion's freeze, and before their runs.

The 27-task marketing track's pre-registration and draw (hashed here as `analysis/tracks/*`) are published redacted as
`bank_v4_mkt/PREREG_TRACKS.md` and `bank_v4_mkt/DRAW_TRACKS.json`; the digests below record the pre-redaction bytes.
Every commitment uses one 32-byte random salt per task, kept secret until audit, so an auditor can be given the
salts of a sampled subset. `../provenance/` holds the exact harness files each round of runs used, matching the
digests recorded in that split's commitment.

Verify a token with:

    openssl ts -verify -data <commitment.json> -in <commitment.json>.tsr -CAfile /etc/ssl/cert.pem

Scripts: `scripts/timestamp_commitments.py` (mint and verify), `scripts/verify_commitment.py`.
