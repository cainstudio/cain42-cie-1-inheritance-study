# CIE-1 inheritance study: plan

**Frozen 20:05 UTC, 16 December 2026, before any run on seeds 1001 to 1016 and before any grid task was scored.** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

## Question
When an engine passes what it found to its successor, does the successor solve more new tasks, and is that worth the total compute?

## Set-up
- **Task:** 4 shown input/output examples of a hidden chain of 3 to 5 operations, and 8 hidden examples. An answer counts only if it fits all 12. Search stops at 12,000 units (1 unit = 1 operation on 1 shown example).
- **Lineage:** one domain and one seed. 8 generations (G0 to G7), each with 200 new tasks. No two tasks in a lineage behave alike on 40 probe inputs.
- **Domains:** number lists, words, and 4x4 colour grids. All tuning used the first two. **No grid task has been scored with any version of this engine.**
- **Worlds:** SAME (5 hidden building blocks, kept for all generations), DRIFT (one block replaced each generation), SWITCH (all replaced each generation), FLAT (nothing shared).
- **Seeds:** 1001 to 1016, never run before this plan was public.

## Versions (same tasks, same limit per task)
| Name | Inherits | What it does |
|---|---|---|
| NEVER | - | Never learns. Also run to 3 times the limit, so it can be read at any equal total work |
| FRESH | nothing | Learns which operation follows which from its own finds |
| SHAPEF | nothing | Also invents operations by joining steps that recur in its finds, and learns what comes before and after them |
| HAND | finished inventions only | SHAPEF, starting with the operations its parent invented. An invention that no find used is retired |
| ALL | all finds | FRESH's learning over every find so far (static inheritance) |
| SHAPE | all finds | SHAPEF's learning over every find so far, always used |
| GUARD | all finds | Chooses per task between NEVER's, FRESH's and ALL's knowledge, by what has worked in this generation |
| EVOF | nothing | Chooses per task between NEVER's, FRESH's and SHAPEF's knowledge |
| EVO2 | all finds | **Full engine:** chooses per task between NEVER's, FRESH's, ALL's and SHAPE's knowledge |
| META2 | all finds, and trust | EVO2, which also inherits how far each option was trusted |

Learning uses only an engine's own finds: programs that fit the 4 shown examples, whether or not they are right on the hidden ones. No version sees a hidden example, a hidden program or a building block. Knowledge is rebuilt every 25 tasks and charged as work: 1 unit per symbol read and per table cell. Smoothing settings were chosen per version on development seeds. Two development-only versions in the code (TRUE, TRUES) learn from the real programs to show the ceiling; they are in no test.

## Planned tests
| Test | Comparison | World | Bar, points | Development (8 lineages) | Prediction |
|---|---|---|---:|---:|---|
| T1 Inheritance helps | EVO2 - EVOF | SAME | 3 | +13.3 | yes |
| T2 First handover | T1 in generation 1 alone | SAME | 3 | +7.3 | yes |
| T3 Repays its cost | EVO2 - NEVER at equal total work | SAME | 3 | +20.8 | yes |
| T4 Unseen domain, inheritance | T1 on grids alone | SAME | 3 | never run | yes |
| T5 Unseen domain, cost | T3 on grids alone | SAME | 3 | never run | yes |
| T6 Finished inventions are worth inheriting | HAND - SHAPEF | SAME | 2 | +8.5 | yes |
| T7 Inventions help | EVO2 - GUARD | SAME | 2 | +7.0 | yes |
| T8 Choosing per task beats always inheriting | EVO2 - SHAPE | mean of 4 | 2 | +1.1 | no |
| T9 Second order | META2 - EVO2 | mean of 4 | 1 | +0.3 | no |
| T10 Gain still rises after generation 2 | slope of EVO2 - EVOF over generations 2 to 7 | SAME | 0.5 per generation | +0.6 | unsure |
| T11 No harm when nothing is shared | EVO2 - NEVER at equal total work | FLAT | above -1 | -2.9 | no |
| T12 Helps find something new | share of brand-new blocks, inherited by nobody, invented whole in their first generation: EVO2 - EVOF | DRIFT | 5 | -16.1 | no |
| T13 Finished inventions survive change | HAND - SHAPEF | DRIFT | 2 | +4.6 | yes |

Means cover generations 1 to 7, the ones that inherit. [tests.py](tests.py) is the exact definition. A test is supported if the Holm-corrected one-sided p is below 0.05, the mean reaches its bar, **and** (T1, T2, T4, T6 to T9, T13) the winner spent no more total work than its control. "Equal total work" raises NEVER's limit, generation by generation, until it has spent what the engine spent, learning included. Each domain has equal weight; whole lineages are the unit.

**Seeds:** 1001 to 1016 in each domain, so 16 lineages per domain and 48 per world, 192 runs. The number was set by running time (about 2 hours).

## Declared in advance
- The bars and the list of tests were set after seeing the development numbers above. Predictions of failure are kept as tests on purpose.
- Reported without a test: every version in every world, gains per generation, SHAPE - SHAPEF, GUARD - ALL, wrong answers, CPU seconds, break-even in tasks, the result if learning were charged 3, 10 or 30 times more, inventions made, and each invention's history.
- Sorting and queue work are not charged as units; CPU seconds cover them.
- Tests without an equal-total-work control give every version the same limit per task. A better engine finishes sooner, so in development this favoured the controls.
- If a run crashes, the same seed is rerun. No seed is dropped or replaced.
- The worlds are built from repeated blocks, which favours an engine that looks for repeated blocks. FLAT is the check on that.
- Passing on every find is the same as one engine that never forgets. Only HAND hands over finished objects.
- Joining repeated steps into new operations is a known idea (for example DreamCoder and Stitch). What is tested is whether **inheriting** them pays. An AI agent (Claude) wrote the engine, the learning rules and the worlds; the engine finds the operations itself.
- T9 covers one thing only: inheriting trust in learning methods. It cannot establish recursive self-improvement, and T10 cannot show open-ended compounding.
- T4 and T5 show that the engine works in an unseen domain. They do not show knowledge moving from one domain to another: each lineage stays in its own domain.
- A second Claude session reviewed this plan and will rescore the raw answers with its own code. That is an internal check.

## Development record
`dev/` holds the screens, including the ones that failed. Inventing operations without learning where they belong gained almost nothing at first (19.6% v 19.4%). A first version of T1 used an unfair control, which review caught.
