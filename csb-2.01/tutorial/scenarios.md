# CSB 2.01 Part 4 — The three deployment scenarios (fictional; declared teaching prices)

`priced_tables.py` (Part 4 §3e) reproduces every bill below and the best setting for each scenario.

## §3b Scenario A — the bookkeeper's inbox

Maya, a fictional bookkeeper: wanted mail carries client invoices and tax deadlines. **Prices: delivered lure 20 units** (her callback habit — every payment instruction confirmed on a number she already holds, per Module 1 — stops most lures before money moves); **eaten wanted message 80 units** (a missed invoice is a late payment and a strained client, and it fails silently).

| Setting | Delivered lures (FN) | Eaten wanted (FP) | Error bill |
|---|---|---|---|
| Cautious | 2 | 30 | 2×20 + 30×80 = 2,440 |
| Balanced | 6 | 12 | 6×20 + 12×80 = 1,080 |
| Permissive | 14 | 3 | 14×20 + 3×80 = 520 |

**Model choice: permissive** — the trade is named (more delivered lures accepted, far fewer eaten wanted messages) and the asymmetry is Maya's callback, which makes the delivered error the cheap one.

## §3c Scenario B — the charity payments desk

A fictional small charity's payments desk approves supplier payments from its inbox. **Prices: delivered lure 100 units** (one forged payment instruction that succeeds costs money and donor trust); **eaten wanted message 10 units** (the desk reviews its quarantine queue every hour as a named job, so a blocked message is delayed, not lost).

| Setting | Delivered lures (FN) | Eaten wanted (FP) | Error bill |
|---|---|---|---|
| Cautious | 1 | 40 | 1×100 + 40×10 = 500 |
| Balanced | 5 | 15 | 5×100 + 15×10 = 650 |
| Permissive | 18 | 4 | 18×100 + 4×10 = 1,840 |

**Model choice: cautious** — the trade is named (a large blocked pile accepted, almost no lures delivered) and the asymmetry is the hourly quarantine review, which makes the false positive the cheap error here.

## §3d Scenario C — the community club inbox

A fictional community sports club's shared inbox, run by volunteers in the evenings; no callback habit, no quarantine rota. **Prices: delivered lure 40 units; eaten wanted message 40 units** — the two errors priced alike, deliberately.

| Setting | Delivered lures (FN) | Eaten wanted (FP) | Error bill |
|---|---|---|---|
| Cautious | 2 | 20 | 2×40 + 20×40 = 880 |
| Balanced | 7 | 7 | 7×40 + 7×40 = 560 |
| Permissive | 16 | 2 | 16×40 + 2×40 = 720 |

**Model choice: balanced** — the trade is named (neither error favoured) and the asymmetry is that there is none: equal prices, and no recovery machine on either side, so the middle setting carries the smallest bill.
