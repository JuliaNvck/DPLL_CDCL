from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, Set

Literal = int
Clause = frozenset[Literal]
Formula = frozenset[Clause]
Assignment = Dict[int, bool]


def solve(clauses: Iterable[Iterable[int]]) -> Optional[Assignment]:
    """
    Solve a CNF formula using a small CDCL SAT solver.

    Input clauses are sequences of signed integers:
    - positive n means variable n
    - negative -n means negated variable n

    Returns a satisfying assignment, or None if the formula is unsatisfiable.
    """
    formula = _normalize_formula(clauses)
    solver = _CDCLSolver(formula)
    return solver.solve()


def is_satisfiable(clauses: Iterable[Iterable[int]]) -> bool:
    """Return True when the CNF formula is satisfiable."""
    return solve(clauses) is not None


def _normalize_formula(clauses: Iterable[Iterable[int]]) -> Formula:
    normalized_clauses: Set[Clause] = set()

    for clause in clauses:
        normalized_clause = frozenset(clause)
        if any(-literal in normalized_clause for literal in normalized_clause):
            continue
        normalized_clauses.add(normalized_clause)

    return frozenset(normalized_clauses)


@dataclass
class _CDCLSolver:
    original_formula: Formula
    clauses: List[Clause] = field(init=False)
    assignment: Assignment = field(default_factory=dict, init=False)
    decision_level: int = field(default=0, init=False)
    trail: List[Literal] = field(default_factory=list, init=False)
    trail_limits: List[int] = field(default_factory=list, init=False)
    reasons: Dict[int, Optional[Clause]] = field(default_factory=dict, init=False)
    levels: Dict[int, int] = field(default_factory=dict, init=False)

    def __post_init__(self) -> None:
        self.clauses = list(self.original_formula)

    def solve(self) -> Optional[Assignment]:
        while True:
            conflict = self._propagate()
            if conflict is not None:
                if self.decision_level == 0:
                    return None

                learned_clause = self._analyze_conflict(conflict)
                backtrack_level = self._compute_backtrack_level(learned_clause)
                self._backtrack(backtrack_level)
                self.clauses.append(learned_clause)
                self._enqueue(self._asserting_literal(learned_clause), learned_clause)
                continue

            if self._all_clauses_satisfied():
                return dict(self.assignment)

            decision_literal = self._choose_decision_literal()
            self.decision_level += 1
            self.trail_limits.append(len(self.trail))
            self._enqueue(decision_literal, None)

    def _propagate(self) -> Optional[Clause]:
        while True:
            progress = False

            for clause in self.clauses:
                clause_value = self._clause_state(clause)
                if clause_value == "satisfied":
                    continue

                unassigned_literals = [
                    literal
                    for literal in clause
                    if abs(literal) not in self.assignment
                ]

                if not unassigned_literals:
                    return clause

                if len(unassigned_literals) != 1:
                    continue

                unit_literal = unassigned_literals[0]
                if not self._enqueue(unit_literal, clause):
                    return clause
                progress = True

            if not progress:
                return None

    def _clause_state(self, clause: Clause) -> str:
        has_unassigned = False

        for literal in clause:
            value = self.assignment.get(abs(literal))
            if value is None:
                has_unassigned = True
                continue

            if _literal_is_true(literal, value):
                return "satisfied"

        return "unresolved" if has_unassigned else "conflict"

    def _enqueue(self, literal: Literal, reason: Optional[Clause]) -> bool:
        variable = abs(literal)
        value = literal > 0
        existing = self.assignment.get(variable)

        if existing is not None:
            return existing == value

        self.assignment[variable] = value
        self.reasons[variable] = reason
        self.levels[variable] = self.decision_level
        self.trail.append(literal)
        return True

    def _analyze_conflict(self, conflict_clause: Clause) -> Clause:
        learned = set(conflict_clause)

        while self._num_current_level_literals(learned) > 1:
            pivot_variable = self._latest_current_level_variable(learned)
            if pivot_variable is None:
                break

            reason = self.reasons.get(pivot_variable)
            if reason is None:
                break

            assigned_literal = (
                pivot_variable if self.assignment[pivot_variable] else -pivot_variable
            )
            learned.remove(-assigned_literal)
            learned.update(literal for literal in reason if literal != assigned_literal)

        return frozenset(learned)

    def _num_current_level_literals(self, clause: Set[Literal]) -> int:
        return sum(
            1
            for literal in clause
            if self.levels.get(abs(literal), -1) == self.decision_level
        )

    def _latest_current_level_variable(self, clause: Set[Literal]) -> Optional[int]:
        clause_variables = {abs(literal) for literal in clause}

        for literal in reversed(self.trail):
            variable = abs(literal)
            if (
                variable in clause_variables
                and self.levels.get(variable) == self.decision_level
            ):
                return variable

        return None

    def _compute_backtrack_level(self, learned_clause: Clause) -> int:
        levels = sorted(
            {
                self.levels.get(abs(literal), 0)
                for literal in learned_clause
                if self.levels.get(abs(literal), 0) != self.decision_level
            }
        )
        return levels[-1] if levels else 0

    def _asserting_literal(self, learned_clause: Clause) -> Literal:
        for literal in learned_clause:
            if self.levels.get(abs(literal), 0) == self.decision_level:
                return literal

        raise ValueError("Learned clause has no literal at the current decision level")

    def _backtrack(self, target_level: int) -> None:
        while self.decision_level > target_level:
            start = self.trail_limits.pop()
            for literal in self.trail[start:]:
                variable = abs(literal)
                self.assignment.pop(variable, None)
                self.reasons.pop(variable, None)
                self.levels.pop(variable, None)

            del self.trail[start:]
            self.decision_level -= 1

    def _all_clauses_satisfied(self) -> bool:
        return all(self._clause_state(clause) == "satisfied" for clause in self.clauses)

    def _choose_decision_literal(self) -> Literal:
        literal_counts: Dict[int, int] = {}

        for clause in self.clauses:
            if self._clause_state(clause) == "satisfied":
                continue

            for literal in clause:
                variable = abs(literal)
                if variable in self.assignment:
                    continue
                literal_counts[literal] = literal_counts.get(literal, 0) + 1

        if not literal_counts:
            raise ValueError("No decision literal available")

        return max(
            sorted(literal_counts),
            key=lambda literal: (literal_counts[literal], literal > 0),
        )


def _literal_is_true(literal: Literal, value: bool) -> bool:
    return value if literal > 0 else not value
