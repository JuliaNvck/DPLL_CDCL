from __future__ import annotations

from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple

Literal = int
Clause = frozenset[Literal]
Formula = frozenset[Clause]
Assignment = Dict[int, bool]


def solve(clauses: Iterable[Iterable[int]]) -> Optional[Assignment]:
    """
    Solve a CNF formula using the DPLL algorithm.

    Input clauses are sequences of signed integers:
    - positive n means variable n
    - negative -n means negated variable n

    Returns a satisfying assignment, or None if the formula is unsatisfiable.
    """
    formula = _normalize_formula(clauses)
    return _dpll(formula, {})


def is_satisfiable(clauses: Iterable[Iterable[int]]) -> bool:
    """Return True when the CNF formula is satisfiable."""
    return solve(clauses) is not None


def _normalize_formula(clauses: Iterable[Iterable[int]]) -> Formula:
    normalized_clauses: Set[Clause] = set()

    for clause in clauses:
        normalized_clause = frozenset(clause)
        normalized_clauses.add(normalized_clause)

    return frozenset(normalized_clauses)


def _dpll(formula: Formula, assignment: Assignment) -> Optional[Assignment]:
    simplified = _simplify_formula(formula, assignment)
    if simplified is None:
        return None
    if not simplified:
        return assignment

    unit_literal = _find_unit_literal(simplified)
    if unit_literal is not None:
        return _dpll(simplified, _extend_assignment(assignment, unit_literal))

    pure_literal = _find_pure_literal(simplified)
    if pure_literal is not None:
        return _dpll(simplified, _extend_assignment(assignment, pure_literal))

    branching_literal = _choose_literal(simplified)

    positive_branch = _dpll(
        simplified, _extend_assignment(assignment, branching_literal)
    )
    if positive_branch is not None:
        return positive_branch

    return _dpll(simplified, _extend_assignment(assignment, -branching_literal))


def _simplify_formula(formula: Formula, assignment: Assignment) -> Optional[Formula]:
    simplified_clauses: Set[Clause] = set()

    for clause in formula:
        clause_is_satisfied = False
        remaining_literals: Set[Literal] = set()

        for literal in clause:
            value = assignment.get(abs(literal))
            if value is None:
                remaining_literals.add(literal)
                continue

            if _literal_is_true(literal, value):
                clause_is_satisfied = True
                break

        if clause_is_satisfied:
            continue
        if not remaining_literals:
            return None

        simplified_clauses.add(frozenset(remaining_literals))

    return frozenset(simplified_clauses)


def _find_unit_literal(formula: Formula) -> Optional[Literal]:
    for clause in formula:
        if len(clause) == 1:
            return next(iter(clause))
    return None


def _find_pure_literal(formula: Formula) -> Optional[Literal]:
    literal_polarities: Dict[int, Set[bool]] = {}

    for clause in formula:
        for literal in clause:
            variable = abs(literal)
            polarity = literal > 0
            literal_polarities.setdefault(variable, set()).add(polarity)

    for variable, polarities in literal_polarities.items():
        if len(polarities) == 1:
            return variable if True in polarities else -variable

    return None


def _choose_literal(formula: Formula) -> Literal:
    for clause in formula:
        for literal in clause:
            return abs(literal)
    raise ValueError("Cannot choose a literal from an empty formula")


def _extend_assignment(assignment: Assignment, literal: Literal) -> Assignment:
    updated = dict(assignment)
    updated[abs(literal)] = literal > 0
    return updated


def _literal_is_true(literal: Literal, value: bool) -> bool:
    return value if literal > 0 else not value
