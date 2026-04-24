# Hard Problems With >10x CDCL Speedup

These are fixed-seed random 3-SAT instances where the current `cdcl.py`
implementation was re-measured against `dpll.py` and showed a stable
greater-than-10x median speedup.

Methodology:
- Each case was timed for 21 runs.
- Speedup is `median(DPLL runtime) / median(CDCL runtime)`.
- All cases below were SAT for both solvers.

| Benchmark | Vars | Clauses | Seed | DPLL median (ms) | CDCL median (ms) | Speedup |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| random_3sat_n32_m128_s18 | 32 | 128 | 18 | 24.896 | 1.358 | 18.33x |
| random_3sat_n34_m136_s9 | 34 | 136 | 9 | 30.855 | 1.899 | 16.25x |
| random_3sat_n36_m144_s17 | 36 | 144 | 17 | 25.810 | 1.860 | 13.88x |
| random_3sat_n32_m160_s54 | 32 | 160 | 54 | 24.600 | 1.748 | 14.08x |
| random_3sat_n36_m144_s39 | 36 | 144 | 39 | 29.338 | 2.069 | 14.18x |
| random_3sat_n32_m128_s19 | 32 | 128 | 19 | 15.684 | 1.233 | 12.72x |
| random_3sat_n34_m136_s62 | 34 | 136 | 62 | 23.721 | 1.900 | 12.49x |
| random_3sat_n34_m136_s79 | 34 | 136 | 79 | 22.447 | 2.123 | 10.57x |

These problems are stored as DIMACS CNF files under `benchmarks/hard_cases/`
and can be regenerated with `python3 benchmarks/generate_gt10x_benchmarks.py`.
