# CAIN-42 CIE-1: does it pay to inherit what earlier generations found?

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

**Yes, when the world stays the same.** An engine that inherits solved 12.9 more puzzles in every 100 than the same engine starting fresh, and it repaid its full cost. The gain kept growing for eight generations and also appeared in a domain the engine had never run on. **When the world changes, the advantage fades or turns into harm.** Improving the way it learns did not help (+0.28 points, pass mark 1), so this is not recursive self-improvement.

The [plan](PLAN.md) was public before the final run. 9 of its 13 tests are supported, and all 12 yes/no predictions were right.

## Planned tests
Differences are in percentage points of tasks solved, with 95% intervals. 192 lineages: 3 domains, 4 worlds, 16 seeds.

| Test | Difference | Pass mark | Supported |
|---|---:|---:|---|
| T1 Inheritance helps | +12.9 [11.6, 14.3] | 3 | **Yes** |
| T2 The first handover already helps | +7.0 [5.3, 8.7] | 3 | **Yes** |
| T3 It repays its cost, at equal total work | +18.9 [17.4, 20.4] | 3 | **Yes** |
| T4 It helps in an unseen domain (grids) | +14.8 [12.7, 17.2] | 3 | **Yes** |
| T5 It repays its cost there too | +21.7 [19.2, 24.5] | 3 | **Yes** |
| T6 Passing on finished inventions alone helps | +10.0 [9.0, 11.1] | 2 | **Yes** |
| T7 Inventing operations helps | +5.4 [4.1, 6.7] | 2 | **Yes** |
| T8 Choosing per task beats always inheriting | +1.7 [1.3, 2.1] | 2 | No |
| T9 Second order: inheriting trust in its learning methods | +0.3 [-0.1, 0.6] | 1 | No |
| T10 The gain still rises after generation 2 | +1.35 a generation [1.0, 1.7] | 0.5 | **Yes** |
| T11 No harm when tasks share nothing | -2.9 [-3.2, -2.6] | above -1 | No |
| T12 It helps find brand-new building blocks | -7.4 [-10.7, -4.2] | 5 | No |
| T13 Inventions still help when one block changes each generation | +4.8 [4.0, 5.5] | 2 | **Yes** |

## Tasks solved by generation, %
Mean of the three domains.

| World and engine | G0 | G1 | G2 | G3 | G4 | G5 | G6 | G7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Nothing changes:** never learns | 7.7 | 8.2 | 8.4 | 7.9 | 8.6 | 8.6 | 8.0 | 8.1 |
| learns, inherits nothing (EVOF) | 13.6 | 13.1 | 13.4 | 12.6 | 13.2 | 13.1 | 13.7 | 13.3 |
| full engine, inherits (EVO2) | 13.1 | 20.1 | 23.2 | 24.4 | 27.6 | 28.2 | 29.0 | **30.4** |
| always uses what it inherits (SHAPE) | 13.0 | 24.2 | 27.7 | 29.3 | 31.5 | 33.2 | 33.5 | **35.6** |
| **One block changes each generation:** inherits nothing (EVOF) | 13.7 | 13.1 | 12.6 | 12.0 | 12.4 | 13.3 | 12.2 | 12.1 |
| inherits every find (EVO2) | 13.7 | 17.4 | 17.5 | 14.2 | 13.2 | 11.9 | 11.5 | 11.5 |
| inherits only finished inventions (HAND) | 15.9 | 19.9 | 19.2 | 17.0 | 18.2 | 18.3 | 17.3 | **18.5** |

## What this shows
- **Old finds go stale.** With one block changing each generation, passing on every find helped for three handovers, then the advantage was gone. Passing on only finished inventions, and retiring unused ones, stayed ahead. These rows were not planned tests of one against the other, so this is a lead for the next study.
- **Inheriting narrows the search.** Engines that inherited found fewer brand-new blocks: 14 of 336, against 39 for the engine that inherited nothing.
- **When every block changes each generation, inheriting hurts** by 1.5 to 3.5 points in every generation.
- **When tasks share nothing, never learning is best.**

## Limits
- The worlds are built from repeated blocks, which favours an engine that looks for repeated blocks.
- The tasks are small puzzles. They say little about general problem solving.
- Passing on every find is the same as one engine that never forgets. Only HAND hands over finished objects.
- T4 and T5 show the engine works in an unseen domain, not that knowledge moved between domains: each lineage stays in one.
- Nothing here compares an earlier and a later improver from the same start. A separate study is being prepared for that.
- Joining repeated steps into new operations is a known method ([DreamCoder](https://arxiv.org/abs/2006.08381), [Stitch](https://arxiv.org/abs/2211.16605)). An AI agent (Claude) wrote the engine, its learning rules and the worlds. The engine finds the operations itself.
- **Random numbers, found after the run:** neighbouring seeds use different stretches of one random stream. In the SWITCH world the stretches overlap, because a lineage uses 1.27 to 1.51 million draws and seeds are 1,000,003 apart. On development seeds 1 and 2 for lists, none of 1,600 tasks were identical and 2 had the same inputs. The other worlds checked do not overlap. No engine is favoured, but SWITCH lineages are not fully independent. SWITCH enters only T8 and T9, which were not supported.
- All checks were internal. Nobody outside the project has reproduced this study.

## Check it yourself
`./verify.sh` needs only g++ (C++20) and python3. It rebuilds every task, reruns every answer with separately written operations, and reproduces the tables and tests. `./tamper_test.sh` changes copies of the results and confirms that the verifier notices. To repeat the whole run: `./run.sh 1001 1016 OUTDIR` (about 3.5 hours with one job at a time).

- [results/TESTS.txt](results/TESTS.txt): planned tests · [results/ANALYSIS.txt](results/ANALYSIS.txt): every version, world and generation, break-even and higher learning prices
- `results/genome_*.jsonl.gz`: history of every invention · `results/raw/`: every answer
- [blind_rescore/](blind_rescore/README.md): second scorer and its locked verdicts
- [FINAL_REPORT.md](FINAL_REPORT.md): first-cycle report in 16 points
- `dev/`: development runs, including failed ones · `FROZEN.sha256`: plan and code as frozen
