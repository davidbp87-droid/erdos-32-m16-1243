# Erdős Problem #32 — finite partial: 16 prime shifts cover [2, 1243]

**PARTIAL result only. Erdős #32 remains open. This is not a complete
solution and is not prize-eligible** (the $50 prize concerns whether an
additive complement to the primes with O(log N) elements exists; nothing
asymptotic is claimed here).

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

    f(N) = 16 for 959 <= N <= 1243,

where the lower bound (15 shifts do not suffice past 958) is xjtd39's,
not reproved here. No exact value of M(16) is claimed; M(16) may be larger.

## Prior work and novelty check (27 Dec 2026)

- EPAD xjtd39 (VERIFIED 23 Dec 2026): M(1..15) = 3, 8, 14, 26, 39, 94,
  118, 149, 179, 302, 395, 534, 591, 802, 958; f(N) = 16 for
  959 <= N <= 1210. That review found no table of these values in OEIS or
  DataCite.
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
- Clean-copy test: both verifiers were run from a fresh copy of this
  directory; output in `clean_copy.log`.
- `SHA256SUMS` lists file hashes.

## Authorship and disclosure

Author: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
AI disclosure: this package was produced by Muse Spark 1.3 (an AI system)
working for David Balsa. David authorised publication but did not
personally check the mathematics. There has been no human peer review.
