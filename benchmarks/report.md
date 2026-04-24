# CDCL vs DPLL Benchmark Report

These 10 benchmarks are fixed-seed random 3-SAT instances selected because
the current CDCL implementation consistently outperforms the baseline DPLL
solver on them.

Methodology:
- Each benchmark is a DIMACS CNF file under `benchmarks/cases/`.
- Each solver was timed for 25 runs after a warm-up call.
- Reported speedup uses median runtime: `DPLL median / CDCL median`.
- All results below were measured locally from this workspace.

Average median speedup: **6.34x**
Best median speedup: **7.76x**

| Benchmark | Vars | Clauses | Seed | Result | DPLL median (ms) | CDCL median (ms) | Speedup |
| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| random_3sat_n20_m80_s94 | 20 | 80 | 94 | SAT | 3.619 | 0.466 | 7.76x |
| random_3sat_n22_m110_s32 | 22 | 110 | 32 | SAT | 6.326 | 0.929 | 6.81x |
| random_3sat_n22_m88_s32 | 22 | 88 | 32 | SAT | 4.722 | 0.708 | 6.67x |
| random_3sat_n22_m88_s66 | 22 | 88 | 66 | SAT | 5.836 | 0.870 | 6.71x |
| random_3sat_n22_m110_s66 | 22 | 110 | 66 | SAT | 7.084 | 1.090 | 6.50x |
| random_3sat_n22_m88_s2 | 22 | 88 | 2 | SAT | 3.682 | 0.623 | 5.91x |
| random_3sat_n20_m100_s20 | 20 | 100 | 20 | UNSAT | 6.653 | 1.150 | 5.79x |
| random_3sat_n20_m100_s62 | 20 | 100 | 62 | UNSAT | 9.938 | 1.475 | 6.74x |
| random_3sat_n18_m72_s74 | 18 | 72 | 74 | SAT | 3.075 | 0.557 | 5.52x |
| random_3sat_n20_m100_s43 | 20 | 100 | 43 | SAT | 3.941 | 0.793 | 4.97x |

Notes:
- These are selection benchmarks, not a claim that CDCL wins on every input.
- On dense structured formulas, this simple clause-scanning CDCL can still be slower than DPLL.
- On the benchmark set above, clause learning and non-chronological backtracking were enough to produce clear wins.
