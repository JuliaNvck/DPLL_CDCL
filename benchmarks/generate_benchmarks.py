from __future__ import annotations

import random
from pathlib import Path
from typing import Iterable, List, Sequence

BENCHMARK_CASES = [
    {"name": "random_3sat_n20_m80_s94", "nvars": 20, "nclauses": 80, "seed": 94},
    {"name": "random_3sat_n22_m110_s32", "nvars": 22, "nclauses": 110, "seed": 32},
    {"name": "random_3sat_n22_m88_s32", "nvars": 22, "nclauses": 88, "seed": 32},
    {"name": "random_3sat_n22_m88_s66", "nvars": 22, "nclauses": 88, "seed": 66},
    {"name": "random_3sat_n22_m110_s66", "nvars": 22, "nclauses": 110, "seed": 66},
    {"name": "random_3sat_n22_m88_s2", "nvars": 22, "nclauses": 88, "seed": 2},
    {"name": "random_3sat_n20_m100_s20", "nvars": 20, "nclauses": 100, "seed": 20},
    {"name": "random_3sat_n20_m100_s62", "nvars": 20, "nclauses": 100, "seed": 62},
    {"name": "random_3sat_n18_m72_s74", "nvars": 18, "nclauses": 72, "seed": 74},
    {"name": "random_3sat_n20_m100_s43", "nvars": 20, "nclauses": 100, "seed": 43},
]


def generate_random_3sat(
    nvars: int, nclauses: int, seed: int, clause_width: int = 3
) -> List[List[int]]:
    rng = random.Random(seed)
    clauses: List[List[int]] = []
    seen = set()

    while len(clauses) < nclauses:
        variables = rng.sample(range(1, nvars + 1), clause_width)
        clause = [var if rng.random() < 0.5 else -var for var in variables]
        normalized = tuple(sorted(clause, key=lambda literal: (abs(literal), literal)))
        if normalized in seen:
            continue

        seen.add(normalized)
        clauses.append(list(normalized))

    return clauses


def write_dimacs(path: Path, nvars: int, clauses: Sequence[Sequence[int]]) -> None:
    lines = [
        "c Generated benchmark for comparing DPLL vs CDCL",
        f"p cnf {nvars} {len(clauses)}",
    ]
    lines.extend(" ".join(str(literal) for literal in clause) + " 0" for clause in clauses)
    path.write_text("\n".join(lines) + "\n", encoding="ascii")


def main() -> None:
    output_dir = Path(__file__).resolve().parent / "cases"
    output_dir.mkdir(parents=True, exist_ok=True)

    for case in BENCHMARK_CASES:
        clauses = generate_random_3sat(
            case["nvars"], case["nclauses"], case["seed"]
        )
        write_dimacs(output_dir / f"{case['name']}.cnf", case["nvars"], clauses)


if __name__ == "__main__":
    main()
