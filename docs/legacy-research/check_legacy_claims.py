#!/usr/bin/env python3
"""Exact counterexamples for the dated legacy-claims review. No dependencies."""
from fractions import Fraction as Q
import json
import sys

def inv_imag(a, b):
    return -b / (a * a + b * b)

def main():
    beta, gamma, t = Q(51, 100), Q(20), Q(20)
    half = Q(1, 2)
    # Transcribe the two denominators in the historical displayed formula.
    measured = abs(inv_imag(half - beta, t - gamma)
                   + inv_imag(half - (1 - beta), t + gamma))
    closed_form = 2 * gamma / ((beta - half) ** 2 + 4 * gamma ** 2)
    claimed_floor = Q(1, 8) / (abs(1 - 2 * beta) * gamma)
    if measured != closed_form or not measured < claimed_floor:
        raise ArithmeticError("legacy bound witness failed")
    # Independent of the phase formula: an outer product cannot be positive
    # definite in dimension > 1. Exact witness for a two-dimensional case.
    v, u = (1, 2), (2, -1)
    matrix = tuple(tuple(a * b for b in v) for a in v)
    u_p_u = sum(u[i] * matrix[i][j] * u[j] for i in range(2) for j in range(2))
    if u == (0, 0) or u_p_u != 0:
        raise ArithmeticError("rank-one positivity witness failed")
    # A synthetic pair of spectra; not claimed to be zeta zero sets.
    center = [(half, sign * gamma) for sign in (-1, 1) for _ in range(2)]
    shifted = [(real, sign * gamma) for real in (1 - beta, beta) for sign in (-1, 1)]
    project = lambda points: sorted(y for _, y in points)
    if project(center) != project(shifted) or set(center) == set(shifted):
        raise ArithmeticError("ordinate projection witness failed")
    return {
        "phase_bound": {
            "beta": str(beta), "gamma": str(gamma), "t": str(t),
            "exact_phase_magnitude": str(measured), "asserted_minimum": str(claimed_floor),
            "contradicts_claimed_bound": True,
        },
        "positivity": {"v": v, "nonzero_u": u, "u_transpose_P_u": u_p_u},
        "ordinate_projection": {
            "center_ordinates": [str(y) for y in project(center)],
            "shifted_ordinates": [str(y) for y in project(shifted)],
            "real_parts_differ": True, "synthetic_only": True,
        },
    }

if __name__ == "__main__":
    json.dump(main(), sys.stdout, indent=2, sort_keys=True)
    print()
