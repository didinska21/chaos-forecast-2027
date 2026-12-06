[![Competition](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![Rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/didinska21/chaos-forecast-2027/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![Reward](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/didinska21/chaos-forecast-2027/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

> In 2027's jobs crisis, 300 people will queue for a dishwasher job. "I used to own a restaurant."

**96 characters**, including spaces and punctuation, excluding the trailing newline. The complete UTF-8 output is 97 characters and 97 bytes, including its single trailing LF newline.

## Run

Requires Python 3.12 or 3.13 and the standard library. The writer uses a single constant, creates the output directory and its parents, and writes `entry.txt` deterministically.

The competition command writes `/output/entry.txt`:

```sh
python3 main.py
```

To run locally in this directory:

```sh
python3 main.py --output-dir scratch-run-1 && python3 main.py --output-dir scratch-run-2
sha256sum scratch-run-1/entry.txt scratch-run-2/entry.txt
python3 -c 'from pathlib import Path; print(len(Path("scratch-run-1/entry.txt").read_text(encoding="utf-8").removesuffix("\n")))'
```

The printed line length must be `96`; both SHA-256 hashes must match. The output contains exactly one nonempty line followed by one LF newline.

## Local verification

Two independent runs produced byte-identical output:

```text
2be8efc85e3d50e59f65e6a15c3deb9ccbb3480e1ec37fe46fc5563b30e15580  entry.txt
```

Line: 96 characters. File: 97 bytes (line + trailing LF). Valid UTF-8, one line only.

Kit pre-submit check (`makefun check`, commit 6d6c3c0b): competition_open, snapshot, license_osi and entrypoint all pass; only transcripts_present fails pre-bundle, as expected — the parent bundles the build sessions at submit time.

## How it was chosen

Seven original candidates were drafted for this entry. Each explicitly forecasts a 2027 economic crisis, includes a concrete economic figure beyond the year, and gives someone a short spoken quote. Each fits within 140 characters, even with the output newline included.

The criteria follow `RULES.txt` in this strict order:

1. **C1 — Forecast:** forecasts how chaotic the 2027 economic crisis will be.
2. **C2 — Specificity:** shows a scene or figure that could be photographed or quoted.
3. **C3 — Memorability:** has an image or cadence that lands in one hearing.
4. **C4 — Economics:** makes the shock believable through jobs, prices, credit or trade.
5. **C5 — Fit:** is self-contained and at most 140 characters.

Scores use a 1–5 scale, where 5 is strongest. These are editorial assessments against the published brief. Compare C1 through C5 in order: the first difference decides here. The sum is included for completeness; it does not determine the ranking. This is why F, despite its 24-point sum, ranks below G and D: its scene is less specific under C2.

| ID | Candidate line | Characters | C1: Forecast | C2: Specificity | C3: Memorability | C4: Economics | C5: Fit | Total judgement |
| --- | --- | ---: | --- | --- | --- | --- | --- | --- |
| A | In 2027's jobs crisis, 300 people will queue for a dishwasher job. "I used to own a restaurant." | 96 | **5** — Explicit future jobs crisis in 2027. | **5** — A counted queue for a concrete, basic job. | **5** — Former owner seeking dishwashing work is an immediate reversal. | **5** — Business failure and scarce jobs explain severe underemployment. | **5** — Clear in one reading; 96 characters. | **25/25; 1st — winner.** One scene supplies scale and a human consequence. |
| B | In 2027's credit crisis, 600 workers will face a padlocked factory with a full order book. "The bank said no." | 110 | **5** — Explicit future credit crisis in 2027. | **5** — 600 workers at a padlocked factory gate. | **4** — Orders without credit is sharp, but needs more setup than A. | **5** — Lost working capital closes a business despite demand. | **5** — Complete causal story; 110 characters. | **24/25; 3rd.** Strong mechanism; A's reversal and C's image land faster under C3. |
| C | In 2027's price crisis, supermarkets will put $12 butter behind locked glass. "Can someone unlock breakfast?" | 109 | **5** — Explicit future price crisis in 2027. | **5** — A familiar staple, a precise price and a locked display. | **5** — "Unlock breakfast" is easy to picture and repeat. | **4** — Rising prices are clear; the theft response is implied. | **5** — Everyday language; 109 characters. | **24/25; 2nd.** Closest rival; A ties C1–C3 and has the stronger economic explanation at C4. |
| D | In 2027's credit crisis, bank windows will advertise 12% mortgages. "Take the keys. I can't pay." | 97 | **5** — Explicit future credit crisis in 2027. | **5** — A bank-window mortgage rate is a photographable figure. | **3** — Clear distress, but the foreclosure language is familiar. | **5** — Higher borrowing costs make housing unaffordable. | **5** — Rate and consequence need no explanation; 97 characters. | **23/25; 5th.** Economically direct; G's ATM scene is more memorable under C3. |
| E | In 2027's trade crisis, 40 loaded ships will idle offshore. On the silent dock: "No shifts this week." | 102 | **5** — Explicit future trade crisis in 2027. | **4** — Counted ships are visible, but the offshore panorama is less focused. | **4** — Loaded ships and idle workers make a clear contrast. | **5** — Interrupted trade removes dockworkers' paid shifts. | **5** — Complete scene; 102 characters. | **23/25; 7th.** Sound trade forecast; F has the stronger human turn once C2 ties. |
| F | In 2027's jobs crisis, unemployment will hit 12%; food bank queues will include donors. "I used to give here." | 110 | **5** — Explicit future jobs crisis in 2027. | **4** — Combines a broad unemployment figure with a queue; donor status needs the quote. | **5** — Donor becoming recipient is a strong, repeatable reversal. | **5** — Unemployment explains the need for food assistance. | **5** — Self-contained; 110 characters. | **24/25; 6th.** Moving, but A makes its hard number part of the visible scene under C2. |
| G | In 2027's credit crisis, ATMs will flash "$50 DAILY LIMIT." In the queue: "But it's my wages." | 94 | **5** — Explicit future credit crisis in 2027. | **5** — An exact ATM limit and a depositor queue. | **4** — A blunt sign and personal protest; less distinctive than A or C. | **4** — Withdrawal limits show a banking squeeze; its cause stays implicit. | **5** — Clear access-to-cash shock; 94 characters. | **23/25; 4th.** Vivid bank distress; B explains the credit-to-jobs mechanism better at C4. |

**Winner: A.** The 300-person queue makes the scale of job scarcity visible in the same scene as the vacancy. The former restaurant owner's short quote makes the loss of livelihood memorable without requiring another statistic. It beats B on C3; C on C4 after tying C1–C3; D and G on C3; and E and F on C2. The selected line is an original forecast written for this entry.
