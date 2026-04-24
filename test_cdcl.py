import unittest

from cdcl import is_satisfiable, solve


class CDCLTests(unittest.TestCase):
    def test_empty_formula_is_satisfiable(self) -> None:
        self.assertEqual(solve([]), {})

    def test_empty_clause_is_unsatisfiable(self) -> None:
        self.assertIsNone(solve([[]]))
        self.assertFalse(is_satisfiable([[]]))

    def test_single_unit_clause(self) -> None:
        self.assertEqual(solve([[1]]), {1: True})

    def test_unsatisfiable_formula(self) -> None:
        self.assertIsNone(solve([[1], [-1]]))
        self.assertFalse(is_satisfiable([[1], [-1]]))

    def test_satisfiable_formula_with_branching(self) -> None:
        clauses = [[1, 2], [-1, 2], [1, -2]]
        assignment = solve(clauses)
        self.assertIsNotNone(assignment)
        self.assertTrue(_satisfies(clauses, assignment))

    def test_cdcl_recovers_from_conflicting_decision(self) -> None:
        clauses = [
            [1, 2],
            [1, 6],
            [1, 7],
            [-1, 3],
            [-3, 4],
            [-3, 5],
            [-4, -5],
        ]

        assignment = solve(clauses)
        self.assertIsNotNone(assignment)
        self.assertTrue(_satisfies(clauses, assignment))
        self.assertFalse(assignment.get(1, True))


def _satisfies(clauses, assignment) -> bool:
    if assignment is None:
        return False

    for clause in clauses:
        if not any(
            assignment.get(abs(literal), False) == (literal > 0) for literal in clause
        ):
            return False

    return True


if __name__ == "__main__":
    unittest.main()
