import unittest

from dpll import is_satisfiable, solve


class DPLLTests(unittest.TestCase):
    def test_empty_formula_is_satisfiable(self) -> None:
        self.assertEqual(solve([]), {})

    def test_single_unit_clause(self) -> None:
        self.assertEqual(solve([[1]]), {1: True})

    def test_unsatisfiable_formula(self) -> None:
        self.assertIsNone(solve([[1], [-1]]))
        self.assertFalse(is_satisfiable([[1], [-1]]))

    def test_satisfiable_formula_with_branching(self) -> None:
        assignment = solve([[1, 2], [-1, 2], [1, -2]])
        self.assertIsNotNone(assignment)
        self.assertTrue(_satisfies([[1, 2], [-1, 2], [1, -2]], assignment))

    def test_pure_literal_elimination(self) -> None:
        assignment = solve([[1, 2], [1, 3], [-2, 3]])
        self.assertIsNotNone(assignment)
        self.assertTrue(_satisfies([[1, 2], [1, 3], [-2, 3]], assignment))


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
