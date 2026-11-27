# claude-opus-5-5 Free

Standalone desktop workspace for Anthropic's **Claude Opus 5.5** (`1M` context, `128K` max output, always-on adaptive thinking) with configurable Sonnet fallback and rate-cap guards.

<img width="627" height="306" alt="images1" src="https://github.com/user-attachments/assets/6e73c665-8863-41af-8d8b-92b209dadfa7" />
<img width="1536" height="1024" alt="images2" src="https://github.com/user-attachments/assets/6233eecb-3ffb-4c75-83b9-cab450ab6c3b" />

## Pricing & Evaluations

> [!TIP]
> Cached reads on Opus 5.5 cost `$0.20 / MTok` (60% below Opus 5), making long multi-file refactors significantly cheaper when system prefixes stay stable.

| Metric | Value | Notes |
| --- | --- | --- |
| Standard API Rate | `$4.00 / $20.00` per MTok | ~40% lower total workload cost vs Opus 5 |
| Context & Output | `1,000,000` / `128,000` tokens | Always-on adaptive thinking effort scaling |
| Terminal-Bench 4.0 | `66.4%` | Leading command-line & autonomous coding score |
| GDPval-AA v2.1 | `1,846 Elo` | High-precision knowledge & financial analysis |

<img width="733" height="408" alt="images3" src="https://github.com/user-attachments/assets/673f17b3-d7b3-4c5f-86eb-f520cf66b398" />
<img width="576" height="288" alt="images4" src="https://github.com/user-attachments/assets/76d42201-2e37-4e16-ab40-764a1dc18b67" />
<img width="631" height="312" alt="images5" src="https://github.com/user-attachments/assets/b83617ba-1ea0-43ce-a720-9f48305e2394" />

## Fallback Router Package

`opus_router/` includes Python helpers (`fallback.py`, `pricing.py`) for automatic handoff from Opus 5.5 to Sonnet 5.5 when quota ceilings trigger.

## Workspace Captures

<table>
<img width="2400" height="1256" alt="images6" src="https://github.com/user-attachments/assets/dd52a75a-64fa-4524-950f-55932fddfca6" />

</table>
