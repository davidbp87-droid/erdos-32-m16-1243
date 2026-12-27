#!/usr/bin/env python3
"""Verifier 2 (independent, trial division, no sieve, no shared code)."""
import json
A = json.load(open("witness.json"))["shifts"]
def is_prime(m):
    if m < 2: return False
    d = 2
    while d*d <= m:
        if m % d == 0: return False
        d += 1 if d == 2 else 2
    return True
missing = [n for n in range(2, 1244) if not any(is_prime(n-a) for a in A)]
print("missing in [2,1243]:", missing)
assert not missing
assert not any(is_prime(1244-a) for a in A)
# mutated witness must fail
B = A[:-1] + [220]
assert [n for n in range(2, 1244) if not any(is_prime(n-b) for b in B)]
print("negative control (219->220) fails as required: OK")
print("PASS2")
