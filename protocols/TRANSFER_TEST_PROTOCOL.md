# Mate OperatorBench V1: transfer test protocol

This protocol tests one question: does training an agent on Mate's synthetic-store environment make it better at real
stores it has never seen, compared with spending the same training compute on unrelated work? A lab runs the training.
Mate runs the held-out real-store evaluation. Both fix the design, the metrics and the decision rule before training
starts, and the result is published whatever it shows.

A null result is plausible. On the hardened real-store split, agents that solve most synthetic-store tasks still fail
most real ones. That is why the test is pre-registered.

## 1. Design at a glance

| Part | Choice |
|---|---|
| Arms | A0: the base checkpoint. A1: base + synthetic-store training. A2: base + the same compute on unrelated tasks. A3 (recommended): base + the same compute on the lab's best alternative commerce or data-analysis training. |
| Training seeds | 3 per trained arm |
| Primary test set | Real stores, routine split: 105 pre-registered tasks, frozen, never shown during training |
| Secondary test set | Real stores, hardened split: 7 tasks, frozen 4 December 2026 |
| Training check | Synthetic stores, hidden test split |
| Runs | 5 per task per checkpoint, in one harness, with fixed settings |
| Primary result | A1 minus A2 in task-level solve rate on the routine split |

## 2. Pre-registration

Before any training run, the lab and Mate fix and sign:

- the base checkpoint, by an identifier the lab can later prove;
- the training method for each arm: RL or supervised, the reward, the hyperparameters, and the compute budget
  (optimizer steps, tokens processed, rollouts), identical across A1, A2 and A3;
- the training seeds;
- exactly what A2 and A3 train on;
- the checkpoint rule: the final checkpoint at the fixed budget. Nobody picks a checkpoint using any real-store result;
- the inference settings for evaluation (temperature, reasoning effort, token limits), identical across arms;
- the harness version (git commit) and the analysis code (SHA-256);
- the metrics and the decision rule in sections 6 and 7.

Mate publishes the SHA-256 of the signed document on signing, in the public OperatorBench repository or as an
embargoed OSF registration, and publishes the full text with the results. Changes are numbered amendments, each with a
date, a reason and a hash. An amendment made after the first real-store evaluation run is reported as a deviation.

**Headroom.** The test needs a base checkpoint that solves well under 90% of synthetic-store tasks; otherwise the
environment has little left to teach. Mate and the lab check this on A0 with the published development tasks before
signing. The lab may pick a smaller or earlier model to leave headroom.

## 3. Arms

- **A0, base.** The base checkpoint with no training here. It anchors both contrasts.
- **A1, synthetic stores.** Training on the synthetic-store environment only: stores the lab generates with Mate's
  simulator from seeds in the registered training range, plus the published development tasks and their keys. The
  reward comes from the OperatorBench grader: the share of fields right, or 1 if solved and 0 if not (the lab registers
  which).
  The agent uses the same tool as in evaluation: a Python sandbox over the store's files.
- **A2, compute-matched control.** The same optimizer steps, tokens, rollouts and hyperparameters, on unrelated tasks
  that use the same Python tool: for example, data analysis on public datasets from outside commerce. Nothing about
  orders, payments, refunds, shipping or tax. A2 separates "commerce training helps" from "any extra tool-use training
  helps".
- **A3, the lab's best alternative (recommended).** The same compute on the lab's own or public commerce, finance or
  data-analysis training. A1 against A3 answers the commercial question: does Mate's environment beat what the lab
  already has?

## 4. Held-out evaluation sets

- **Real stores, routine (primary).** 105 month-end tasks across 7 families: sales summary, sales tax by jurisdiction,
  shipping speed, new versus returning customers, money back, discount codes, and money collected. The stores were never
  used in earlier work and were drawn by a pre-registered seeded rule, with no model in the loop. The split is frozen
  with salted SHA-256 commitments, published before any evaluation run.
- **Real stores, hardened (secondary).** 7 tasks, frozen 4 December 2026 (root `18a1234cb672…`). They were kept
  because one model failed them, and there are only 7, so this comparison is descriptive.
- **Synthetic stores, hidden test (training check).** Every task. A1 must beat A0 here, with the 95% interval above zero.
  If it does not, training did not take, and the transfer question stays unanswered.
- **Optional fresh set.** If a lab-designed set of 30 to 50 tasks on newly cleared stores exists before evaluation, it
  is a further held-out set. Forty tasks detect an effect of about 11 points with the same runs.

**Never shown during training.** Real-store packs and keys stay on Mate's systems. The lab's training team never
receives them. No training decision and no checkpoint choice uses a real-store result. If an audit or adjudication
changes a key during the study, that task is voided for every arm.

## 5. Harness and run rules

- One harness: the Mate API harness at the registered commit. Neutral instruction; Python 3 with pandas, numpy and
  duckdb; no network; at most 70 tool calls and 60 minutes per run; one submission.
- Mate runs every real-store evaluation against endpoints the lab provides. Each checkpoint has a code, and Mate learns
  which code is which arm only after grading is locked.
- If the lab cannot expose its checkpoints, Mate installs the harness and the real packs in an isolated evaluation
  environment at the lab, run by staff outside the training team. The packs are deleted after the runs. The keys stay
  with Mate, which grades the answers.
- A run that fails for an infrastructure reason (API error, harness crash) reruns up to twice. A model failure (no
  answer, wrong format, out of time or tool calls) counts as wrong.
- Grading: the OperatorBench grader against the frozen keys. Every run goes in the run ledger: arm code, seed, task,
  run, solved, fields right, dollar error.

## 6. Metrics

**Primary:** task-level solve rate on the routine split. For each task, take the share of its runs solved, pooling the
arm's checkpoints; then take the mean over tasks. The contrast is A1 − A2.

**Secondary:**

- A1 − A0 and A1 − A3 on the routine split;
- all three contrasts on the hardened split;
- field accuracy;
- material money error rate: runs with a money field off by more than 1% and by more than 1.00 in the store's
  currency;
- median dollar error on failed runs;
- reliability: the share of tasks solved in all 5 runs, per checkpoint;
- false-alarm rate: on routine-split fields where the status-trusting answer equals the key, the share the run gets
  wrong. Training that teaches "statuses lie" could make an agent void real phone orders; this measures it;
- cost per solved task, in tokens;
- the training check on the synthetic hidden test split.

**Exploratory:** results by family and by record mechanism.

## 7. Analysis and decision rule

- **Intervals:** 95%, from a two-level bootstrap with 10,000 resamples. Resample tasks with replacement, paired across
  arms; then resample checkpoints within each arm.
- **Decision rule** on the primary contrast, A1 − A2:
  - positive transfer: the interval lies entirely above zero;
  - negative transfer: the interval lies entirely below zero;
  - no detectable transfer: the interval includes zero. The report also states the largest gain the interval rules
    out.
- **Harm check:** if A1's false-alarm rate is higher than A2's with the interval above zero, the report says so beside
  the headline.
- If the training check fails, the report calls the transfer result inconclusive, not negative.
- No other contrast decides the headline.

## 8. Power: how many tasks, runs and seeds

The routine split's 105 tasks are fixed. The levers are runs per task and training seeds per arm. Checkpoints trained
from different seeds differ in skill, and that difference is noise against the arm effect, so seeds matter more than
runs.

Mate simulated the study. Assumptions: task difficulty varies widely (logit SD 2.0); the training effect varies by task
(logit SD 0.5); the base solve rate is 35% to 50%; checkpoints trained from different seeds differ with an SD of about
3 points of solve rate. The table gives the smallest A1 − A2 difference the study detects with 80% power at two-sided
5%:

| Training seeds per arm | Runs per task per checkpoint | Detectable difference, routine split (105 tasks) |
|---|---|---|
| 1 | 3 | 15 points |
| 1 | 5 | 14 points |
| 3 | 3 | 9 points |
| 3 | 5 | 8.5 points |
| 3 | 8 | 8 to 8.5 points |
| 5 | 5 | 7 points |

- With steadier checkpoints (seed-to-seed SD about 1.5 points), 3 seeds × 5 runs detect about 6 points. With noisier
  ones (about 4.5 points), about 12.
- The 7-task hardened split is smaller still; its comparison stays descriptive (section 4).
- **Recommendation:** 3 seeds per trained arm (2 at the very least) and 5 runs per task per checkpoint. If the lab
  knows its seed-to-seed spread, Mate reruns the simulation with it before signing.

**Evaluation volume.** 112 real tasks × 5 runs = 560 runs per checkpoint. A0 (1 checkpoint) plus A1 and A2 (3 each)
makes 3,920 runs; with A3, 5,600. Add one run per task per checkpoint for the training check and for the no-pack probe
(section 9).

## 9. Contamination checks

1. **Separation.** Real-store packs and keys never leave Mate (or the isolated evaluation environment). The lab
   confirms in writing that its endpoints keep no evaluation prompts or outputs.
2. **Hidden synthetic stores.** Mate generates the hidden test stores from secret 128-bit seeds, and their task ids do
   not reveal them. The lab trains only on seeds in the registered training range and gives Mate the list.
3. **Simulator separation.** The simulator's calibration statistics and text banks exclude every store in the real
   splits. Mate recomputes the calibration without those stores before the study and publishes a statement. Mate also
   scans the simulator's text banks and catalogs for any string from the real packs. Expected: none.
4. **String overlap scan.** Mate gives the lab salted hashes of distinctive strings from the real packs and questions:
   notes, product titles, discount codes, tags and question sentences. The lab hashes the strings in all fine-tuning
   data for every arm the same way, and reports the matches. Expected: none. Each match is investigated and reported.
5. **No-pack probe.** Each checkpoint answers every real task once with the question and no records. Money fields to
   the cent should almost never be right. Mate investigates any arm that beats A0 on this probe.
6. **Attestations.** The lab: the base checkpoint and every arm saw no OperatorBench real-store material and no Mate
   store data, and A1 saw only simulator output and the published development tasks. Mate: the simulator package holds
   no real-store record or text, and the real packs went only to the evaluation harness.

## 10. Who provides what

| Mate provides | The lab provides |
|---|---|
| The synthetic-store environment: simulator code at a pinned version, the task families, the grader as reward, the registered seed ranges, and a guard that refuses reserved seeds | The base checkpoint, the training stack, and the compute for every arm and seed |
| The published development tasks with keys and solution notes | The A2 and A3 training data, described in the registration |
| The harness at a pinned commit, and every real-store evaluation run | Coded endpoints for every checkpoint, the fixed inference settings, no retention of evaluation traffic, and the inference cost |
| The frozen real-store splits and their published commitments; packs and keys stay with Mate | Training records per arm and seed: steps, tokens, rollouts, and training curves on synthetic development stores |
| The string hashes for the overlap scan, the no-pack probe runs, and the simulator separation statement | The overlap scan of its fine-tuning data, and its attestation |
| The analysis code, the run ledger and a draft report | A factual review of the draft within 14 days |
| The external key audit's findings, when available | |

## 11. Reporting whatever it shows

- Before training, both parties sign that the pre-registered results will be published.
- Within 30 days of the last evaluation run, Mate publishes: the registration and its hash; every deviation; every
  arm's metrics with intervals; the decision under section 7; the training check; the contamination checks; compute per
  arm (relative, if the lab prefers); and the run ledger at task level, with field values withheld for every task whose
  key is not published.
- The lab may stay anonymous ("a frontier AI lab") and may strike confidential training details. It cannot block or
  change the pre-registered results.
- If the study stops before the real-store evaluation, Mate publishes that it was registered and stopped, with the
  reason if one is given.

## 12. Timeline

| Week | Work |
|---|---|
| 0 | Headroom check on A0 with development tasks. Registration signed; hash published. |
| 1 | Mate delivers the environment. Harness integration test on A0, with development tasks only. |
| 2 to 6 | The lab trains every arm and seed. |
| 7 | Mate runs all evaluations. Grading locked; arm codes revealed. |
| 8 | Analysis. Draft report to the lab. |
| 9 to 10 | Lab review. Publication. |

## 13. What Mate completes before registration

1. Freezes the routine split and publishes its commitments.
2. Generates the hidden synthetic test stores from secret 128-bit seeds, with task ids that carry no seed.
3. Recomputes the simulator's calibration without any store in the real splits, and runs the text-bank scan.
4. Packages the environment with the reserved-seed guard.
5. Adds an adapter for the lab's API to the harness.

Mate's cost is about 5 engineer-weeks for these steps, the evaluation runs and the analysis. The lab bears the training
and inference compute.
