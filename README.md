# Erdős Problem #32 — finite partial: 16 prime shifts cover [2, 1243]

**PARTIAL result only. Erdős #32 remains open. This is not a complete
solution and is not prize-eligible** (the $50 prize concerns whether an
additive complement to the primes with O(log N) elements exists; nothing
asymptotic is claimed here).

EPAD verdict (27 Dec 2026, submission kl3z3h,
https://erdosproblemaday.com/submission/kl3z3h): **VERIFIED** for the
finite statement below — the 16 shifts cover [2, 1243] and fail first at
1244, checked by both verifiers here and by the reviewer's own program.
This correction (27 Dec 2026) responds to the reviewer's dependence note
by adding an independent check of xjtd39's 15-shift witness; see the
scope statement in "Independent check of the 15-shift witness" — it
verifies the witness side M(15) ≥ 958 only and does **not** prove
optimality M(15) = 958.

## Claim

Let M(k) be the largest N such that some set A of k non-negative shifts has
every integer n in [2, N] equal to p + a for a prime p and a in A.
Let f(N) be the least k with M(k) >= N.

The 16 shifts

    A = {0, 1, 2, 3, 4, 5, 58, 72, 74, 76, 77, 78, 109, 131, 217, 219}

cover every n in [2, 1243] (and fail at n = 1244). Hence

    M(16) >= 1243.

Combined with the previously verified M(15) = 958 (EPAD submission xjtd39,
VERIFIED 23 Dec 2026, which also gave f(N) = 16 for 959 <= N <= 1210),
this extends the exact range to

    f(N) = 16 for 959 <= N <= 1243.

Dependence, stated exactly: the f(N) = 16 statement needs both
(i) a 16-set covering [2, 1243] — proved here and VERIFIED as kl3z3h —
and (ii) that no 15-set covers [2, 959] (equivalently M(15) <= 958, the
optimality half of M(15) = 958). Part (ii) is xjtd39's exhaustive-solver
result; the EPAD reviewer ran that k = 15 solver but did not rewrite it,
and it is **not reproved in this package**. No exact value of M(16) is
claimed; M(16) may be larger.

## Independent check of the 15-shift witness (27 Dec 2026)

The kl3z3h reviewer wrote that an independent second proof of the
k = 15 bound would be the most useful next step. What is added here is
only the witness half of that bound, and it should not be read as more:

- xjtd39's 15-shift witness, as listed in Txena's public repository
  iamtxena/erdos-32-partial (README table, row k = 15; retrieved
  27 Dec 2026), is
  {0, 1, 2, 8, 9, 10, 16, 17, 63, 79, 174, 175, 333, 341, 532}
  (`witness15_xjtd39.json`).
- `verify15_independent.py`, a new implementation written for this
  correction (deterministic Miller–Rabin primality, bases 2/7/61, no
  code shared with `verify.py`'s sieve or `verify2.py`'s trial
  division), confirms it covers every n in [2, 958] and itself first
  fails at 959. Negative controls: dropping any one of the 15 shifts
  fails at or before 958; the mutated set (532 -> 533) fails at or
  before 958; and the planted claim "covers [2, 959]" is false for this
  set (959 is its only uncovered point in [2, 959]).
- This proves **M(15) >= 958** independently of xjtd39's code. It does
  **not** prove **M(15) = 958**: optimality — no other 15-shift set
  covering [2, 959] — remains xjtd39's single-solver result, run but
  not rewritten by the EPAD reviewer. A genuinely independent proof of
  that no-15-set statement is still outstanding and is the next step
  the reviewer identified; this package does not claim it.

## Prior work and novelty check (27 Dec 2026)

- EPAD xjtd39 (VERIFIED 23 Dec 2026): M(1..15) = 3, 8, 14, 26, 39, 94,
  118, 149, 179, 302, 395, 534, 591, 802, 958; f(N) = 16 for
  959 <= N <= 1210. That review found no table of these values in OEIS or
  DataCite. For k = 11..15 its lower bounds (optimality) rest on the
  submitter's search programs, run but not rewritten by the reviewer;
  for k = 15, a single C++ solver.
- EPAD r5qbv2 / zctrz9 / z2au9p / pnvco3 (VERIFIED Dec 2026) concern the
  different capped-offset quantity F(N), not M(k)/f(N).
- Searches on 27 Dec 2026 of OEIS (including b-files/Links), Zenodo,
  DataCite and EPAD December 2026 claims located no M(16) value and no
  16-shift cover beyond 1210. This is a dated negative search, not a
  priority proof. If a larger cover is already known, this package is a
  rediscovery and the claim should be downgraded accordingly.
- Asymptotic context (not touched here): Radomskii arXiv:2610.14127 and
  Leung's Lean formalisation (Dec 2026) reportedly answer the O(log N)
  variant negatively; not checked here.

## How it was found

Simulated annealing over 16 shifts (`search_sa.c`), cost = weighted count
of uncovered n in [2, 3000], weights exp(-(n-2)/250) + 0.001, run with
`nice -n 10`. Seed chain: seed 33 (2M iters) reached first-uncovered 1147;
restarting from that set, seed 44 (6M iters) reached first-uncovered 1244,
i.e. coverage to 1243. Further restarts (seeds 55, 66, 77) did not improve
1243. A CP-SAT encoding (16 shifts, cover [2,1250]) returned UNKNOWN at
90 s and was not used. Heuristic failure to exceed 1243 proves nothing
about M(16).

## Verification

- `python3 verify.py` — sieve-based check of coverage [2,1243], failure at
  1244, and negative control: removing any single shift breaks coverage.
- `python3 verify2.py` — independent second implementation (trial
  division, no sieve, no shared code) plus a mutated-witness negative
  control (219 -> 220 must fail, and does).
- `python3 verify15_independent.py` — independent Miller–Rabin check of
  xjtd39's 15-shift witness (`witness15_xjtd39.json`): covers [2,958],
  first fails at 959, with drop-one, mutation and planted-claim negative
  controls. Scope: M(15) >= 958 only, not optimality (see above).
- Clean-copy test: all three verifiers were run from a fresh copy of this
  directory; output in `clean_copy.log`.
- `SHA256SUMS` lists file hashes.

## Authorship and disclosure

Author: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
AI disclosure: this package was produced by Muse Spark 1.3 (an AI system,
Meta) working for David Balsa. David authorised publication but did not
personally check the mathematics. There has been no human peer review.
