# Run-time harness provenance

## Two run-time harness folders

`provenance/harness_runtime/` holds the exact files behind the routine, preview, matched-synthetic and first marketing
splits (frozen 3 December). `provenance/harness_runtime_final/` holds the files behind the hardened final split and
the marketing expansion (frozen 4 December); they add the Grok fixes: the assistant message round-trips whole
(reasoning blocks survive tool turns), `max_tokens` 64000, and `reasoning_effort` set for Grok. `grade.py` is
byte-identical in both. Each split's commitment file records the digests of the folder its runs used.

Both folders are the run-time files except for one string redacted after release: the default Google Cloud project name
in `agent.py` (lines 117 and 328) is replaced by `your-gcp-project`. Nothing else differs from what ran.

## Known differences between the released `harness/` and these folders

Beyond the packaging-only changes listed in the repository CHANGELOG:

- `harness/agent.py` fixes a packaging regression the run-time files did not have: the release renamed the plain
  `import os` to `import os as _os`, which broke `os.environ` in the Grok route (line 361). The release now reads
  `_os.environ` there; behavior is unchanged.
- Provider retries: `post_json`-based providers (OpenAI, Gemini, Grok, ChatCompletions) record retry waits and
  exclude them from the run's time budget. The Anthropic SDK's built-in `max_retries=10` waits are not excluded,
  so an Anthropic run's budget includes provider retry waits. This matched the runs recorded here; a future release
  may align it.

## Verification

    shasum -a 256 provenance/harness_runtime/*.py     # compare with the 3 Dec commitments' extras
    shasum -a 256 provenance/harness_runtime_final/*.py  # compare with the 4 Dec commitments' extras
    diff provenance/harness_runtime/grade.py provenance/harness_runtime_final/grade.py
