# -*- coding: utf-8 -*-
"""
Created on Mon May  4 21:42:59 2026

@author: kesha
"""

# Conditional-permutation solver/verifier for the six-output feedback circuit

from itertools import product

N = 5
ID = tuple(range(1, N + 1))


def cycle_to_perm(cycle, n=N):
    """Convert cycle notation, e.g. (1 4 3 5 2), into a tuple mapping."""
    p = list(range(n + 1))
    for i, a in enumerate(cycle):
        p[a] = cycle[(i + 1) % len(cycle)]
    return tuple(p[1:])


def compose(*perms):
    """
    Left-to-right permutation product.
    Product P Q means apply P, then Q.
    """
    result = ID
    for p in perms:
        result = tuple(p[i - 1] for i in result)
    return result


def inverse(p):
    """Return inverse permutation."""
    q = [0] * len(p)
    for i, j in enumerate(p, start=1):
        q[j - 1] = i
    return tuple(q)


def perm_name(p):
    """Pretty-print known permutations."""
    lookup = {
        ID: "*",
        A: "A", Ap: "A'",
        B: "B", Bp: "B'",
        C: "C", Cp: "C'",
        D: "D", Dp: "D'",
        E: "E", Ep: "E'",
    }
    return lookup.get(p, str(p))


def apply_sequence(sequence, values):
    """
    Apply a conditional permutation sequence.

    Each entry is:
        (variable_name, permutation_if_1, permutation_if_0)

    Example:
        ("x1", C, ID) represents {x1 : C, *}
    """
    result = ID
    for var, p_if_1, p_if_0 in sequence:
        selected = p_if_1 if values[var] == 1 else p_if_0
        result = compose(result, selected)
    return result


# ------------------------------------------------------------
# Define the five main permutations
# ------------------------------------------------------------

A = cycle_to_perm([1, 4, 3, 5, 2])
B = cycle_to_perm([1, 4, 5, 2, 3])
C = cycle_to_perm([1, 3, 4, 2, 5])
D = cycle_to_perm([1, 2, 4, 5, 3])
E = cycle_to_perm([1, 4, 2, 3, 5])

Ap = inverse(A)
Bp = inverse(B)
Cp = inverse(C)
Dp = inverse(D)
Ep = inverse(E)


# ------------------------------------------------------------
# Check identities from the notes
# ------------------------------------------------------------

identity_checks = {
    "A = C B C' B'": compose(C, B, Cp, Bp) == A,
    "B = C D C' D'": compose(C, D, Cp, Dp) == B,
    "C = D E D' E'": compose(D, E, Dp, Ep) == C,
    "D = E B E' B'": compose(E, B, Ep, Bp) == D,
    "E = D A D' A'": compose(D, A, Dp, Ap) == E,
}

print("Identity checks:")
for k, v in identity_checks.items():
    print(f"  {k}: {v}")


# ------------------------------------------------------------
# Boolean functions solved from the circuit
# ------------------------------------------------------------

def f1_bool(x1, x2, x3):
    return x1 & (x2 | x3)


def f2_bool(x1, x2, x3):
    return x2 | (x1 & x3)


def f3_bool(x1, x2, x3):
    return x3 & (x1 | x2)


def f4_bool(x1, x2, x3):
    return x1 | (x2 & x3)


def f5_bool(x1, x2, x3):
    return x2 & (x1 | x3)


def f6_bool(x1, x2, x3):
    return x3 | (x1 & x2)


# ------------------------------------------------------------
# Conditional-permutation sequences
# Each sequence should evaluate to A when f_i = 1
# and to identity * when f_i = 0.
# ------------------------------------------------------------

seq_f1 = [
    ("x1", C, ID),
    ("x2", ID, D),
    ("x3", ID, C),
    ("x2", ID, Dp),
    ("x3", B, compose(Cp, B)),
    ("x1", Cp, ID),
    ("x2", ID, C),
    ("x3", ID, D),
    ("x2", ID, Cp),
    ("x3", Bp, compose(Dp, Bp)),
]

seq_f2 = [
    ("x1", D, ID),
    ("x3", C, ID),
    ("x1", Dp, ID),
    ("x3", compose(Cp, B), B),
    ("x2", ID, C),
    ("x1", C, ID),
    ("x3", D, ID),
    ("x1", Cp, ID),
    ("x3", compose(Dp, Bp), Bp),
    ("x2", A, compose(Cp, A)),
]

seq_f3 = [
    ("x3", C, ID),
    ("x1", ID, D),
    ("x2", ID, C),
    ("x1", ID, Dp),
    ("x2", B, compose(Cp, B)),
    ("x3", Cp, ID),
    ("x1", ID, C),
    ("x2", ID, D),
    ("x1", ID, Cp),
    ("x2", Bp, compose(Dp, Bp)),
]

seq_f4 = [
    ("x2", D, ID),
    ("x3", C, ID),
    ("x2", Dp, ID),
    ("x3", compose(Cp, B), B),
    ("x1", ID, C),
    ("x2", C, ID),
    ("x3", D, ID),
    ("x2", Cp, ID),
    ("x3", compose(Dp, Bp), Bp),
    ("x1", A, compose(Cp, A)),
]

seq_f5 = [
    ("x2", C, ID),
    ("x1", ID, D),
    ("x3", ID, C),
    ("x1", ID, Dp),
    ("x3", B, compose(Cp, B)),
    ("x2", Cp, ID),
    ("x1", ID, C),
    ("x3", ID, D),
    ("x1", ID, Cp),
    ("x3", Bp, compose(Dp, Bp)),
]

seq_f6 = [
    ("x1", D, ID),
    ("x2", C, ID),
    ("x1", Dp, ID),
    ("x2", compose(Cp, B), B),
    ("x3", ID, C),
    ("x1", C, ID),
    ("x2", D, ID),
    ("x1", Cp, ID),
    ("x2", compose(Dp, Bp), Bp),
    ("x3", A, compose(Cp, A)),
]


sequences = {
    "f1 = x1(x2 + x3)": (seq_f1, f1_bool),
    "f2 = x2 + x1x3": (seq_f2, f2_bool),
    "f3 = x3(x1 + x2)": (seq_f3, f3_bool),
    "f4 = x1 + x2x3": (seq_f4, f4_bool),
    "f5 = x2(x1 + x3)": (seq_f5, f5_bool),
    "f6 = x3 + x1x2": (seq_f6, f6_bool),
}


# ------------------------------------------------------------
# Verify each sequence against its Boolean function
# ------------------------------------------------------------

print("\nVerification:")
for name, (seq, f_bool) in sequences.items():
    print(f"\n{name}")
    print("x1 x2 x3 | Boolean | Permutation | Correct")
    print("------------------------------------------")

    all_ok = True

    for x1, x2, x3 in product([0, 1], repeat=3):
        values = {"x1": x1, "x2": x2, "x3": x3}

        expected_bool = f_bool(x1, x2, x3)
        expected_perm = A if expected_bool == 1 else ID

        actual_perm = apply_sequence(seq, values)

        ok = actual_perm == expected_perm
        all_ok = all_ok and ok

        print(
            f" {x1}  {x2}  {x3}  |    {expected_bool}    | "
            f"{perm_name(actual_perm):>11} | {ok}"
        )

    print(f"Sequence correct: {all_ok}")


# ------------------------------------------------------------
# Optional: print final Boolean functions
# ------------------------------------------------------------

print("\nFinal Boolean functions:")
print("  f1 = x1(x2 + x3)")
print("  f2 = x2 + x1x3")
print("  f3 = x3(x1 + x2)")
print("  f4 = x1 + x2x3")
print("  f5 = x2(x1 + x3)")
print("  f6 = x3 + x1x2")