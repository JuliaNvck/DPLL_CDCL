from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from benchmarks.generate_benchmarks import generate_random_3sat, write_dimacs

GT10X_CASES = [
    {"name": "random_3sat_n32_m128_s18", "nvars": 32, "nclauses": 128, "seed": 18},
    {"name": "random_3sat_n34_m136_s9", "nvars": 34, "nclauses": 136, "seed": 9},
    {"name": "random_3sat_n36_m144_s17", "nvars": 36, "nclauses": 144, "seed": 17},
    {"name": "random_3sat_n32_m160_s54", "nvars": 32, "nclauses": 160, "seed": 54},
    {"name": "random_3sat_n36_m144_s39", "nvars": 36, "nclauses": 144, "seed": 39},
    {"name": "random_3sat_n32_m128_s19", "nvars": 32, "nclauses": 128, "seed": 19},
    {"name": "random_3sat_n34_m136_s62", "nvars": 34, "nclauses": 136, "seed": 62},
    {"name": "random_3sat_n34_m136_s79", "nvars": 34, "nclauses": 136, "seed": 79},
]


def main() -> None:
    output_dir = Path(__file__).resolve().parent / "hard_cases"
    output_dir.mkdir(parents=True, exist_ok=True)

    for case in GT10X_CASES:
        clauses = generate_random_3sat(
            case["nvars"], case["nclauses"], case["seed"]
        )
        write_dimacs(output_dir / f"{case['name']}.cnf", case["nvars"], clauses)


if __name__ == "__main__":
    main()
