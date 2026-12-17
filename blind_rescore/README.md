# Blind rescore
A second Claude session wrote `rescore.py` and `costs.py` from the public plan. They share no code with the study's scorer. They were frozen at 20:08 UTC on 16 December, before any final result had been read. This is an internal check, not an outside one.

Result: 679,670 answers rerun and 0 bad; 13,824 learning costs recounted and 0 different; the same 13 verdicts and the same effect sizes as `results/TESTS.txt`.

- The first rescore stopped at 23:42 UTC when its session closed. It was started again from the beginning with the same files. Its output was locked by hash at 00:22:29 UTC on 17 December (`LOCKED.sha256`), before the study's own scoring began and before anyone opened a result.
- By then one session had taken over the whole study, so the same session ran both scorers.
- `run_rescore.sh` and `blocks.tsv` were added after the scorer was frozen, and hashed in `HELPERS.sha256` before the rescore. The script only runs the frozen code in pieces that fit in memory.
- The p values differ slightly because each scorer draws its own random sign flips.
- The compiled task generator and its task files are not included: `../verify.sh` rebuilds the tasks from source.
