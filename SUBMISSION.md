Erdős #32 — PARTIAL (finite, computational): M(16) >= 1243, extending
f(N) = 16 to 959 <= N <= 1243. Correction 27 Dec 2026 after EPAD
verdict kl3z3h (VERIFIED): independent check of xjtd39's 15-shift
witness added; witness side only, optimality not reproved (see below).

M(k) = largest N such that k non-negative shifts A have every n in [2,N]
equal to a prime plus an element of A; f(N) = least such k.
The 16 shifts {0,1,2,3,4,5,58,72,74,76,77,78,109,131,217,219} cover
[2,1243] and fail at 1244, so M(16) >= 1243 (EPAD kl3z3h, VERIFIED
27 Dec 2026). With xjtd39's verified M(15) = 958 and f(N) = 16 on
959..1210, the exact range extends to 959..1243. Dependence: f(N) = 16
also needs that no 15-set covers [2,959]; that optimality half of
M(15) = 958 is xjtd39's solver result, which the EPAD reviewer ran but
did not rewrite, and it is not reproved here.

New in this correction: xjtd39's 15-shift witness
{0,1,2,8,9,10,16,17,63,79,174,175,333,341,532} (Txena's public repo
iamtxena/erdos-32-partial, README row k=15, retrieved 27 Dec 2026) is
checked by a new independent implementation (verify15_independent.py,
deterministic Miller-Rabin, no shared code with the sieve/trial-division
verifiers): it covers [2,958], first fails at 959, and drop-one,
mutation (532->533) and planted-claim (covers to 959) negative controls
all fail as required. This independently proves M(15) >= 958 only. It
does NOT prove optimality M(15) = 958; an independent proof that no
15-set covers [2,959] remains outstanding, as the kl3z3h reviewer noted.
No exact M(16), nothing asymptotic; #32 stays open and this is not
prize-eligible.

Novelty checked 27 Dec 2026: OEIS incl. b-files/Links, Zenodo/DataCite,
EPAD Dec 2026 claims — no M(16) or 16-shift cover beyond 1210 located
(dated negative search, not a priority proof). The capped-offset F(N)
tables (r5qbv2 etc.) are a different quantity.

Found by simulated annealing (search_sa.c, nice -n 10); verified by two
independent programs (sieve and trial division) with negative controls,
the added Miller-Rabin witness check, and a clean-copy run.

Author: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
AI disclosure: produced by Muse Spark 1.3 (Meta); David authorised
publication but did not personally check the mathematics; no human
peer review.
