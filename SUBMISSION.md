Erdős #32 — PARTIAL (finite, computational): M(16) >= 1243, extending
f(N) = 16 to 959 <= N <= 1243.

M(k) = largest N such that k non-negative shifts A have every n in [2,N]
equal to a prime plus an element of A; f(N) = least such k.
The 16 shifts {0,1,2,3,4,5,58,72,74,76,77,78,109,131,217,219} cover
[2,1243] and fail at 1244, so M(16) >= 1243. With xjtd39's verified
M(15) = 958 and f(N) = 16 on 959..1210, the exact range extends to
959..1243. The 15-shift lower bound is xjtd39's, not reproved here.
No exact M(16), nothing asymptotic; #32 stays open and this is not
prize-eligible.

Novelty checked 27 Dec 2026: OEIS incl. b-files/Links, Zenodo/DataCite,
EPAD Dec 2026 claims — no M(16) or 16-shift cover beyond 1210 located
(dated negative search, not a priority proof). The capped-offset F(N)
tables (r5qbv2 etc.) are a different quantity.

Found by simulated annealing (search_sa.c, nice -n 10); verified by two
independent programs (sieve and trial division) with negative controls
and a clean-copy run.

Author: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
AI disclosure: produced by Muse Spark 1.3; David authorised publication
but did not personally check the mathematics; no human peer review.
