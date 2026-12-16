# PC-90051 research log · 16 December 2026 UTC

[Redacted timestamped tool record](trace/actions.jsonl): selected calls and outputs from the research session. Excludes unrelated tasks, private paths, identifying session data and administrative activity. Mixed tool calls have descriptive labels, lengthy outputs are excerpted, and source edits may be represented by the corresponding files. Numerical screening data and full positive CLI outputs are included separately.

## 17:08–17:11 · Scope, prior results and analytic obstruction

Read #915 and the prior fixed-pair result #964, its suite, log, numerical generators and verifier format. An initial trial with the PC-90061 basis gave sixth trial frequencies near 7.3092 (auxetic) and 88.82 (near-incompressible). These were only diagnostics. We did not find constructions for these two. Instead, compare the exact free and zero-trace cell spectra. Rigid rotations alone give a bound 12 for the fourth free eigenvalue, just too large for the auxetic comparison with 6π²/5. The odd cubic h(t)=t−t³/2 improves this to 21364/1919. Adding a dilation requires controlling the B mass moment as well as its stiffness. A ball rearrangement gives a fraction-dependent estimate with discriminant −68. Independently integrated h², (h′)² and h′ with SymPy, checked the near-incompressible sufficient bound (58.4148 versus 59.1576 using π > 3.14) and its failure as a general estimate at B fraction one. See limits.pdf. This does not exclude other proof methods.

## 17:11–17:12 · New positive candidates

Used the exact task pinned in #915, not the later uniform verifier. Its original Dockerfile built with rustc 1.97.1. For regeneration in a scratch directory, place the pinned upstream task at official/ and [Chen's pinned tree](https://github.com/bochencs/pc90051-elastic-band-gap-certified/tree/fe304261354c00655c75e41bfa91e55bc86e92b0) at chen/. Copy research/high.py and research/screen.py here. The local dependency paths in those scripts have been shortened for distribution. We used CPython 3.12, NumPy 2.5.5 and SciPy 1.18.1, one BLAS/OMP thread per process and five screen workers; the upstream random seeds are 71 and 17.

```sh
python3 -B screen.py > screen.jsonl
python3 -B chen/research/propose.py epoxy-wc 6 78 2 1 4.197 5.99 1/50000 new
python3 -B chen/research/propose.py epoxy-wc 6 81 1 1 4.579 6.09 1/50000 compact
python3 -B high.py
```

The high-contrast proposal directory was called contrast during development and is published unchanged as submission/. Degenerate eigenvectors may rotate on other systems. Use the supplied rational fields for exact replay. No solver output was used as acceptance evidence. The screen ran for roughly 20 seconds and the full proposals took seconds each on this host. Screen estimates for the selected 78% uncut odd, 78% clipped even and 81% clipped even cores were (4.50086727,6.70242065), (4.19694645,6.03084791) and (4.57818656,6.14189175). Each interval was contracted before verification to leave room for rationalization and the one-sided error proof. No direct certification was attempted at the unrounded estimates.

## 17:12–17:16 · Verification

All three official offline read-only container replays passed; see README commands and raw receipts. Per row in README order, the conservative errors were about 1.999e−5, 1.605e−5, 1.766e−5 against shifts 1/30000, 1/50000, 1/50000. Six negative pivots in each shifted factor bound the negative index of the original CR pencil from above. Only compact used the default CLI budgets. This is a construction submission, not a frozen reusable method.

Independently reconstructed all five tetrahedra per brick by counts, parity, integer determinants and labels, computed phase volumes, diameter constants, CR dimensions, zero boundary data, permutations, canonical input hashes and thresholds. Independent exact six-field assembly with scaled integer cofactors gave all positive rational pivots for a²M−K on all three. Decreasing a by 0.01 gave three negative pivots each time. The official CLI rejected an altered boundary field (receipts/rejected.json). The integrated conditions in the analytic obstruction were checked independently of those discrete calculations. Limits: we use the task's certified sparse factorization and arithmetic model, do not certify optimality and do not infer any gap from discrete samples.
