# First-cycle report: the CIE-1 inheritance study

17 December 2026 · AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

1. **What existed before.** Code from an earlier study, HEART-1, for an engine that learns which operation follows which, and studies in which learning sometimes paid ([SEQREC-1](https://github.com/cainstudio/cain42-seqrec-1-self-training), [ONJOB-1](https://github.com/cainstudio/cain42-onjob-1-learning-study)) and sometimes did not ([V12](https://github.com/cainstudio/cain42-superorganism-v12-compounding-study), [PROOFOPT-1](https://github.com/cainstudio/cain42-proofopt-1-practice-study)).
2. **What was built.** An engine that invents operations, learns where they belong and passes them on for eight generations; a record of every invention; a separate checker and a blind scorer.
3. **What was reused.** The HEART-1 task worlds and learning code.
4. **Mechanisms discovered.** None new to science. The engine itself formed 1,902 inventions in the full version, 418 of which were whole hidden building blocks it had never been shown.
5. **What generation 1 inherited.** Every answer generation 0 found, and what was learned from them. A second version inherited only the finished inventions.
6. **What generation 2 improved.** Where nothing changes, it solved 23.2% of tasks, against 20.1% in generation 1 and 13.4% for an engine that inherited nothing.
7. **Unseen tasks.** Every generation met only new tasks. Inheriting added 12.9 points.
8. **Cross-domain transfer.** Not tested. The engine also worked in a domain it had never run on (+14.8 points), but nothing was carried from one domain to another.
9. **Failures.** Second order: +0.3 points, pass mark 1. No harm without shared structure: failed, -2.9. Finding brand-new blocks: 7.4 points worse. When a block changes each generation, the advantage was gone by generation 5.
10. **Compute used.** 2.2 CPU hours for the final run on one shared two-core server, about 3.5 hours by the clock. No graphics cards and no language-model calls inside the engine. The cost of the AI agent that wrote the study was not measured.
11. **Break-even.** Where nothing changes, the full engine was ahead of never learning for good after a median of 80 tasks, learning included. Where nothing is shared, it never was.
12. **Was recursive improvement shown?** No. Better problem solving was handed down, and the gain kept growing. The way of improving did not itself get better.
13. **Published.** This repository: plan and code (commit `59e237b`, before the final run), every answer, tables, the verifier and the blind rescore.
14. **Independent verification.** None from outside. A second scorer, written separately by another Claude session, agreed on all 13 verdicts.
15. **Still unproven.** Whether an improved improver makes better improvements than the original at equal compute; transfer between domains; anything beyond these puzzle worlds.
16. **Next experiment.** A matched test of the improver itself: the original and the self-improved improver each get the same starting system, practice tasks and compute, and their results are compared on new tasks and in unseen domains. A control has the original do every upgrade. The plan will be public before the final run. A second lead: pass on finished inventions and retire stale ones, tested against passing on everything.

Of the levels in the [growth registry](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/tree/main/evolution/growth), this study bears on levels 0 and 1. It adds nothing to level 2, improvement-capacity growth, except one more test that did not pass.
