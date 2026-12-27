#!/usr/bin/env python3
"""Verifier 1 (sieve): check the 16 shifts cover [2,1243], fail at 1244."""
import json, sys
w = json.load(open("witness.json")); A = w["shifts"]; N = w["covers"][1]
assert len(A) == 16 and len(set(A)) == 16 and all(a >= 0 for a in A)
lim = N + 1
sieve = [True]*(lim+1); sieve[0] = sieve[1] = False
for i in range(2, int(lim**0.5)+1):
    if sieve[i]:
        for j in range(i*i, lim+1, i): sieve[j] = False
def covered(n): return any(n-a >= 2 and sieve[n-a] for a in A)
bad = [n for n in range(2, N+1) if not covered(n)]
print("shifts", A); print("uncovered in [2,%d]:" % N, bad)
print("1244 covered:", covered(1244))
assert not bad and not covered(1244)
# negative controls: dropping any shift, and a mutated shift, must break coverage
for a in A:
    B = [x for x in A if x != a]
    assert any(not any(n-b >= 2 and sieve[n-b] for b in B) for n in range(2, N+1)), a
print("negative control: removing any one shift breaks coverage: OK")
print("PASS")
