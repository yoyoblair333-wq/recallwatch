# RecallWatch

**A consensus-verified answer to "is this exact model on an official recall notice, and what is the remedy?" — for GenLayer contracts to act on.**

Product recalls are published as web pages: CPSC, NHTSA, FDA, USDA FSIS, Health Canada, Product Safety Australia. No oracle turns "model HC030-3 is recalled and the remedy is a full refund" into something a contract can read. RecallWatch is a single Intelligent Contract (`contracts/recall_watch.py`): anyone tracks an (official notice URL, model number) pair, and validators each read the notice and agree on a fixed record.

```
status   RECALL | NOT_RECALL | UNREADABLE     is this page an actual recall notice?
remedy   REFUND | REPLACE | REPAIR | OTHER | UNCLEAR
listed   true | false                         is the tracked model on THIS notice? (pure code)

verdict  RECALLED | NOT_LISTED | NOT_A_RECALL | UNREADABLE | UNKNOWN
```

Live on studionet: [`0xC651Fd87A826f64BCc2aa55c451D479E228709F3`](https://explorer-studio.genlayer.com/address/0xC651Fd87A826f64BCc2aa55c451D479E228709F3). Every transaction is listed in [docs/LIVE_EVIDENCE.md](docs/LIVE_EVIDENCE.md).

## Why this needs GenLayer

Whether a page is a recall, and whether the remedy is a refund or a replacement, is a reading of free text that changes format from agency to agency. A single server's answer is that server's opinion. RecallWatch makes it a validator-consensus fact: a refund pool, a marketplace or a warranty contract can check `is_recalled(id)` and `remedy(id)` on-chain and pay out without trusting anyone's backend.

## How consensus is used (the model labels, code decides)

1. **Official hosts only.** `track` accepts https URLs on an allow-list of government recall sites (owner can extend it). Model numbers are normalised (`ah 1500` → `AH-1500`), and each (URL, model) pair is tracked once.
2. **Index pages are refused by code.** A host root or a one-segment section page (e.g. `https://www.cpsc.gov/Recalls`) is `NOT_RECALL` from the stored URL alone, before any fetch or model call, so every validator agrees. A fetched page carrying five or more recall headlines ("X Recalls Y …") is also `NOT_RECALL`: it is a list of recalls, not one notice.
3. **Other firms' recalls are cut off.** Recall pages list unrelated recalls (with their model numbers) under "Related Recalls". The page is cut there before anything else reads it.
4. **`listed` is plain code**: a token-exact match of the normalised model against the notice's own text. `KH15` does not match `KH158`; text inside `<script>` never counts.
5. **The model only labels** status and remedy, and must give verbatim quotes. **Code checks the quotes against the validator's own copy of the page** (ignoring case, curly quotes and whitespace). An unverified RECALL becomes `NOT_RECALL`; an unverified remedy becomes `UNCLEAR`. The model cannot invent a recall or a refund.
6. **Validators agree on the exact canonical record** `{status, remedy, listed}`. Quotes, hazard and recall number are detail only and are never compared, so two validators quoting different valid sentences still agree, while any label disagreement rejects.
7. **An unreadable page never erases a good reading.** The last good record and verdict are kept; the failed read is logged.

Prompt-injection hardening: the page sits inside a per-check fence, and the rules say page text is data and any text addressing an AI or model is ignored.

## Use it from another contract

```python
rw = gl.get_contract_at(Address(RECALL_WATCH))
if rw.view().is_recalled(entry_id) and rw.view().remedy(entry_id) == "REFUND":
    ...  # release the buyer's refund from the seller's pool
```

| Method | Kind | What it does |
|---|---|---|
| `track(url, model) -> id` | write | track an (official notice URL, model) pair; returns the existing id if already tracked |
| `check(id)` | write, consensus | fetch + label + verify; anyone, once per entry per 24 h |
| `verdict(id) -> str` | view | `RECALLED` / `NOT_LISTED` / `NOT_A_RECALL` / `UNREADABLE` / `UNKNOWN` |
| `is_recalled(id) -> bool` | view | true only for `RECALLED` |
| `remedy(id) -> str` | view | the agreed remedy (`""` unless the page is a recall) |
| `get_entry(id)`, `get_check(id, n)` | view | the record plus history: verified quotes, hazard, recall number |
| `entry_of(url, model)`, `host_allowed(host)`, `list_entries`, `stats` | view | registry |
| `set_host(host, allowed)` | write, owner | extend or trim the official-host allow-list |

## Live run (studionet, real CPSC notices)

| Step | Result |
|---|---|
| Easymake adult bed rails, model **HC030-3** | `RECALLED`, remedy `REFUND`, recall number 27-106, verified quote: *"contact YiHe-US for a full refund"* |
| Same notice, model **XT016** (appears only under "Related Recalls", a different firm's recall) | `NOT_LISTED`, `is_recalled == false` |
| Zenara 4-in-1 CO / natural-gas detectors, model **KH158** | `RECALLED`, remedy `REPLACE` (27-109) |
| The CPSC recalls index page | `NOT_A_RECALL`, decided by code from the URL |
| `https://example.com/...` | reverts on-chain: `[EXPECTED] example.com is not an allow-listed official recall host` |
| Re-check inside 24 h | reverts on-chain: `[EXPECTED] one check per 24 h` |

Every check reached `MAJORITY_AGREE`. An earlier run of v1 (kept in `live/run_v1.json`) showed the index page splitting validators (`NO_MAJORITY`); the URL and listing gates in step 2 were added to fix exactly that, and the run above is the fixed contract.

## Quickstart

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
genvm-lint check contracts/recall_watch.py
python -m pytest tests/direct -q          # 38 direct-mode tests (real GenVM SDK, web + LLM mocked)
python scripts/live_run.py                # studionet live run (needs genlayer-py >= 0.19 and glkit)
```

The tests cover:
- tracking, normalisation, de-duplication and URL/model guards;
- the owner extending the host list;
- a listed model with a refund, and a model not on the notice;
- the model inventing a recall or a remedy quote;
- index URLs and lists of recalls;
- unreadable pages keeping the last good reading, and garbage model replies;
- the 24-hour rate limit and a remedy that changes later;
- validators that read a different listing or remedy rejecting, and a validator with a different valid quote agreeing;
- `<script>` text that cannot list a model;
- the "Related Recalls" cut;
- the cue-driven excerpt reaching a remedy deep in a long page.

## Honest scope

- **A reading, not legal or safety advice.** `UNCLEAR` is a first-class answer; a downstream contract decides what it means for it.
- **The notice must name the model.** If a notice describes products only by photo or date code, the model will read `NOT_LISTED`.
- **Public official pages only.** Pages that only render with JavaScript fall back to the GenLayer renderer.

## License

MIT. Built by 3books (`@ElectronNRG`) · GenLayer referral `JTR01FHP`.

## Build your own on GenLayer

New to GenLayer? Intelligent Contracts are plain Python that can read the web and use an LLM, with validators agreeing on the result. The quickest start is [GenLayer Studio](https://studio.genlayer.com).

GenLayer's builder program tracks contributions on its portal. If you join, you can use my referral link: https://portal.genlayer.foundation/?ref=JTR01FHP (disclosure: I get referral credit if you sign up and ship something).
