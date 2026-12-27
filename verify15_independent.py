#!/usr/bin/env python3
"""Independent check of xjtd39's 15-shift witness (added 27 Dec 2026).

Written from scratch for the kl3z3h correction: primality by deterministic
Miller-Rabin (bases 2, 7, 61, exact for integers < 2^32), sharing no code
with verify.py (sieve) or verify2.py (trial division).

SCOPE, stated plainly: this verifies the witness side only, i.e.
M(15) >= 958 (this set covers [2, 958] and itself first fails at 959).
It does NOT prove optimality M(15) = 958, i.e. that no other 15-shift set
covers [2, 959]. That optimality / lower-bound-on-f part remains xjtd39's
exhaustive solver result; the EPAD reviewer ran that solver but did not
rewrite it (kl3z3h review, 27 Dec 2026). An independent proof of the
no-15-set-covers-[2,959] statement is still the open next step.
"""
import json


def is_prime(m):
    if m < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % p == 0:
            return m == p
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 7, 61):  # deterministic for m < 2^32
        if a % m == 0:
            continue
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def covered(n, A):
    return any(is_prime(n - a) for a in A)


def first_uncovered(A, cap=5000):
    n = 2
    while n <= cap and covered(n, A):
        n += 1
    return n


# Sanity of the primality test itself, incl. Carmichael numbers.
assert [m for m in range(2, 50) if is_prime(m)] == [
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
assert not any(is_prime(m) for m in (561, 1105, 1729, 41041, 958, 959, 1244))
assert is_prime(957) is False and is_prime(953)

w = json.load(open("witness15_xjtd39.json"))
A = w["shifts"]
assert len(A) == 15 and len(set(A)) == 15 and all(a >= 0 for a in A), A
missing = [n for n in range(2, 959) if not covered(n, A)]
print("xjtd39 15 shifts:", A)
print("uncovered in [2,958]:", missing)
assert not missing
print("959 covered by this set:", covered(959, A))
assert not covered(959, A)
assert first_uncovered(A) == 959

# Negative controls: each must break coverage at or before 958.
for a in A:
    B = [x for x in A if x != a]
    f = first_uncovered(B)
    assert f <= 958, (a, f)
print("negative control: dropping any one of the 15 shifts fails <= 958: OK")
B = A[:-1] + [533]
assert first_uncovered(B) <= 958
print("negative control: mutated witness (532 -> 533) fails <= 958: OK")
# Planted false claim control: this set does not cover [2, 959].
assert [n for n in range(2, 960) if not covered(n, A)] == [959]
print("planted-claim control: coverage to 959 is false for this set: OK")

print("PASS15: witness side verified, M(15) >= 958.")
print("NOT proved here: optimality M(15) = 958 (no 15-set covers [2,959]);")
print("that remains xjtd39's solver result, run but not rewritten by EPAD.")
