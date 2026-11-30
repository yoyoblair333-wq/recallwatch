# Live evidence

Rendered by `glkit evidence` from the live-run JSON, which the run script wrote from chain data. Test-network GEN has no value; all keys are throwaway test keys.

Network: Genlayer Studio Network

## Contracts

| Deploy step | Address |
|---|---|
| deploy_recall_watch | [`0xC651Fd87A826f64BCc2aa55c451D479E228709F3`](https://explorer-studio.genlayer.com/address/0xC651Fd87A826f64BCc2aa55c451D479E228709F3) |

## Roles (throwaway keys)

| Role | Address |
|---|---|
| owner | `0x7DA9a7527849c6C970bF5f6225d526F2e8E1C6c9` |
| buyer | `0x710E5beb94c53e4490dB7DeD50A02408CBd5A307` |

## Transactions

| # | Step | Tx | Status | Consensus | Leader execution | Votes | Contract error |
|---|---|---|---|---|---|---|---|
| 1 | deploy_recall_watch | [`0x45263357…10218c`](https://explorer-studio.genlayer.com/tx/0x45263357c52886931b0d3383fcd5310cb33ad9d5f465c46d87c92c4cd710218c) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 2 | track_bed_rails_HC030-3 | [`0x15b0d682…b8fce2`](https://explorer-studio.genlayer.com/tx/0x15b0d68230f865862054ccbab474e82956652e4281a6ed1d4f292215c6b8fce2) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 3 | check_bed_rails_HC030-3 | [`0xdb742724…845edc`](https://explorer-studio.genlayer.com/tx/0xdb742724baff6ddba58ee526a7cff08e83ebdd056baea56f33f35bc403845edc) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 4 | track_bed_rails_XT016_related_recall | [`0x9b876f14…a7d671`](https://explorer-studio.genlayer.com/tx/0x9b876f14fc94c7a922edca15077060e0a89ef7cf6f56461379b8c8c47da7d671) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 5 | check_bed_rails_XT016 | [`0x9b7bf580…d8810e`](https://explorer-studio.genlayer.com/tx/0x9b7bf5805cf475e884cbf00bbbaeb923ee1b6c5148e7f78e24c8307c28d8810e) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 6 | track_detectors_KH158 | [`0x0f41c858…fca538`](https://explorer-studio.genlayer.com/tx/0x0f41c858171a2b938c7d56cbb5b790390145ee345a9097a26faeda0cc8fca538) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 7 | check_detectors_KH158 | [`0x91b71247…f0c076`](https://explorer-studio.genlayer.com/tx/0x91b7124786bf3aa10bcdfb0746b81af2edd6e8e6b02d5b9d91c6427679f0c076) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 8 | track_cpsc_index_page | [`0xf27ab47b…6e0dc7`](https://explorer-studio.genlayer.com/tx/0xf27ab47b46d839f0c3178cbde7e1b4904f3d9739b2e55f2b7a503d4a1d6e0dc7) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 9 | check_cpsc_index_page | [`0x01739e34…69c820`](https://explorer-studio.genlayer.com/tx/0x01739e34f048d521771d9f728447ed06ba7c8420c3669707447407a80869c820) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 10 | non_official_host_must_revert | [`0x6696fb0f…de7bf0`](https://explorer-studio.genlayer.com/tx/0x6696fb0f48a61f9e6828012fed021adce2b410768ee525cb36d3782fbfde7bf0) | finalized/accepted | MAJORITY_AGREE | ERROR | agree 3, idle 2 | [EXPECTED] example.com is not an allow-listed official recall host |
| 11 | recheck_within_24h_must_revert | [`0xf202744d…9469dd`](https://explorer-studio.genlayer.com/tx/0xf202744da554f8831ac03b5263cde6c03602f923108d6c4a9fcc3ded079469dd) | decided/accepted | MAJORITY_AGREE | ERROR | agree 4, idle 1 | [EXPECTED] one check per 24 h; next after 2026-12-01T19:50:35Z |

## State read back from the contracts

### entry_1_bed_rails_HC030-3

```json
{
 "changed_at": "2026-11-30T19:50:35Z",
 "checks": 1,
 "created_at": "2026-11-30T19:50:23Z",
 "creator": "0x710E5beb94c53e4490dB7DeD50A02408CBd5A307",
 "id": 1,
 "last_check": "2026-11-30T19:50:35Z",
 "last_status": "RECALL",
 "listed": true,
 "model": "HC030-3",
 "remedy": "REFUND",
 "url": "https://www.cpsc.gov/Recalls/2027/YiHe-US-Recalls-Easymake-Bed-Rails-Due-to-Risk-of-Serious-Injury-or-Death-from-Entrapment-and-Asphyxiation-Violate-Mandatory-Standard-for-Adult-Portable-Bed-Rails",
 "verdict": "RECALLED"
}
```

### entry_1_check_detail

```json
{
 "at": "2026-11-30T19:50:35Z",
 "detail": {
  "chars": 2246,
  "hazard": "Entrapment and death by asphyxiation",
  "recall_number": "27-106",
  "remedy_quote": "Consumers should stop using the recalled adult portable bed rails immediately and contact YiHe-US for a full refund.",
  "status_quote": "This recall involves Easymake-branded adult portable bed rails, Model HC030-3."
 },
 "record": {
  "listed": true,
  "remedy": "REFUND",
  "status": "RECALL"
 }
}
```

### entry_2_XT016_only_in_related_recalls

```json
{
 "changed_at": "2026-11-30T19:51:10Z",
 "checks": 1,
 "created_at": "2026-11-30T19:51:00Z",
 "creator": "0x710E5beb94c53e4490dB7DeD50A02408CBd5A307",
 "id": 2,
 "last_check": "2026-11-30T19:51:10Z",
 "last_status": "RECALL",
 "listed": false,
 "model": "XT016",
 "remedy": "REFUND",
 "url": "https://www.cpsc.gov/Recalls/2027/YiHe-US-Recalls-Easymake-Bed-Rails-Due-to-Risk-of-Serious-Injury-or-Death-from-Entrapment-and-Asphyxiation-Violate-Mandatory-Standard-for-Adult-Portable-Bed-Rails",
 "verdict": "NOT_LISTED"
}
```

### entry_3_detectors_KH158

```json
{
 "changed_at": "2026-11-30T19:51:51Z",
 "checks": 1,
 "created_at": "2026-11-30T19:51:40Z",
 "creator": "0x710E5beb94c53e4490dB7DeD50A02408CBd5A307",
 "id": 3,
 "last_check": "2026-11-30T19:51:51Z",
 "last_status": "RECALL",
 "listed": true,
 "model": "KH158",
 "remedy": "REPLACE",
 "url": "https://www.cpsc.gov/Recalls/2027/Zenara-Recalls-4-in-1-Plug-in-Steadfast-Haven-Carbon-Monoxide-CO-and-Natural-Gas-Detectors-Due-to-Risk-of-Serious-Injury-or-Death-from-Failure-to-Alert-Consumers-to-Hazardous-Levels-of-Gas-and-CO",
 "verdict": "RECALLED"
}
```

### entry_4_index_page

```json
{
 "changed_at": "2026-11-30T19:52:39Z",
 "checks": 1,
 "created_at": "2026-11-30T19:52:27Z",
 "creator": "0x710E5beb94c53e4490dB7DeD50A02408CBd5A307",
 "id": 4,
 "last_check": "2026-11-30T19:52:39Z",
 "last_status": "NOT_RECALL",
 "listed": false,
 "model": "KH158",
 "remedy": "",
 "url": "https://www.cpsc.gov/Recalls",
 "verdict": "NOT_A_RECALL"
}
```

### is_recalled_1

```json
true
```

### remedy_1

```json
"REFUND"
```

### is_recalled_2

```json
false
```

### remedy_3

```json
"REPLACE"
```

Run finished at 2026-11-30T19:53:12Z.
