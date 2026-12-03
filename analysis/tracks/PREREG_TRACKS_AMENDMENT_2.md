# PREREG_TRACKS amendment 2 (3 December 2026)

Written and hashed before any model was evaluated on any data-track task. Binding together with PREREG_TRACKS.md
(c964d175...) and amendment 1.

## 1. What V1 evaluates

V1 evaluates three families, all built on Mate's own records, whose rights are cleared under section 10.1: **M1**
(lifecycle campaign, month-end), **M2** (email split test readout) and **J6** (organic search page report). Together they
form V1's marketing track: how Mate's emails and pages perform and how their subject lines and versions compare. Every
drawn task of these families is evaluated, apart from draws dropped under section 9.6 before any model ran. The other
families stay pre-registered as written for a later version; V1 reports their design and build state only and makes no
claim from them. This scope was chosen by data rights and by the founder's direction (a benchmark of running a commerce
business, with email A/B tests and marketing performance first), not by any task's content, answer or difficulty.

## 2. Identity families withdrawn

**IF4, IF5 and IF6 are withdrawn.** They measure identity resolution (linking orders and codes to people through
addresses, accounts and devices) rather than the running of a business. Data from Mate's device and identity network
may later be used as an input to commerce questions; no task will ask an agent to perform identity resolution itself.
Their drawn units return to no other family.

## 3. M2 wording: open rate and the open-rate winner

Seven of M2's eight drawn split tests compare different subject lines, so the readout also asks for the open rate and
the version that won on it. The wording becomes (changes in the last two sentences; [D9] and [D11] unchanged):

> In campaign [id] we split recipients between [N] versions of an email from [start date] to [end date], US Eastern
> time[, which moves from EDT to EST on 1 November 2026]. The versions are the email actions under parent action
> [parent id] with at least 1,000 sends between those dates, the period in which all of them were sending: [version A
> is action <id> and version B is action <id>]. As things stand in this export, for each version and for its emails
> sent between those dates, give me the emails delivered, the emails opened, the emails clicked, the open rate (emails
> opened per email delivered) and the click rate (emails clicked per email delivered); then tell me which version won
> on the open rate and which won on the click rate, and where two versions tie on a rate, name the one listed first.
> [D9] Count each email once, however many times it was recorded. [D11]

| Field | Type |
|---|---|
| `delivered` | map, version label to int |
| `opened` | map, version label to int |
| `clicked` | map, version label to int |
| `open_rate_pct` | map, version label to percent, 2 dp |
| `click_rate_pct` | map, version label to percent, 2 dp |
| `open_winner` | string, a version label |
| `winner` | string, a version label (click rate) |

Mechanisms are unchanged (machine opens differing between versions now also move `open_rate_pct` and `open_winner`).
Naive solver: any open and any click count.

## 4. Checks, freeze and runs for the evaluated families

Every evaluated task is checked from its question and pack alone by GPT-6.2 Astra (OpenAI API, Mate harness) and
Gemini 4 Carbon (Mate harness, Vertex AI); disputes are adjudicated under section 9.4. The evaluated tasks are then
frozen with per-task salted commitments, and four models, one per lab (Claude Opus 5.5, GPT-6.2 Astra, Gemini 4 Neon,
Grok 4.20 Reasoning), run each task once in the same harness and with the same neutral instruction as the routine split,
with the data-track role line (section 7.3).
