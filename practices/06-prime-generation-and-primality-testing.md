# 06 - Prime Generation and Primality Testing

> Summary of exercise sheet 06 of Applications of Discrete Models. Not official material.

This class builds a probable-prime generator step by step: random odd candidates, exact tests for small inputs, Fermat and Miller-Rabin rounds, searches for numbers that fool them, and finally probable and safe prime generation. Random sources are passed in as an `rng` argument so tests are reproducible.

## Candidates and density
**Asked:** `odd_candidate(bits, rng)` with exactly `bits` bits and odd; evaluate the density estimate for a given size.

> **Method.** Draw `bits` random bits, then OR in the top bit $2^{b-1}$ (exact length) and the bottom bit 1 (odd). The result lies in $[2^{b-1}, 2^b)$.

> **Example.** $b = 8$: random bits $00101100_2 = 44$; set bit 7: 172; set bit 0: 173.

> **Rule (density).** An odd number near $x$ is prime with probability about $2/\ln x$, so expect about $\ln x/2$ candidates.

> **Example.** 128 bits: $\ln x \approx 128\cdot0.693 \approx 88.7$, about 2.25% per odd candidate, about 44 tries.

`random.Random(seed)` repeats its sequence (good for tests, fatal for keys); `secrets.SystemRandom()` is unpredictable and belongs in security code.

## Exact tests and the small-prime screen
**Asked:** `is_prime_trial(n)` (edge cases $n < 2$, 2, evens), `primes_up_to(limit)` by a sieve, and a look at the cost of trial division.

> **Method.** Trial division: odd divisors up to $\lfloor\sqrt n\rfloor$, about $2^{b/2}$ steps for $b$ bits - exact but infeasible at crypto sizes. Sieve: cross out multiples from $p^2$.

> **Warning.** A small-prime screen only rejects. $899 = 29\cdot31$ passes a screen of all primes below 20.

## Fermat test, pseudoprimes, Carmichael numbers
**Asked:** `fermat_round(n, a)`, a table of witnesses and liars, `fermat_pseudoprimes(base, limit)`, `fermat_probable_prime(n, rounds, rng)`, `is_carmichael(n)` and `carmichael_numbers(limit)`.

> **Method (Fermat round).** Compute $a^{n-1} \bmod n$. Not 1: $n$ is composite and $a$ a witness. Equal to 1: probable prime to base $a$ (a liar if $n$ is composite).

> **Example.** $n = 21$: $2^{20} \equiv 4$, so 2 is a witness; $8^2 = 64 \equiv 1$, so $8^{20} \equiv 1$ and 8 is a liar.

> **Rule (Korselt).** Composite $n$ is Carmichael iff $n$ is square-free and $p - 1 \mid n - 1$ for each prime $p \mid n$.

> **Example.** $1105 = 5\cdot13\cdot17$: $4$, $12$ and $16$ all divide 1104, so 1105 passes Fermat for every coprime base.

Hence more Fermat rounds cannot fix the test: passing is never a proof.

## Miller-Rabin
**Asked:** `decompose_twos(value)` giving $(s, d)$ with value $= 2^s d$, $d$ odd; the squaring chain $a^d, a^{2d}, \dots, a^{n-1}$; classify seven given $(n, a)$ pairs from their chains; `miller_rabin_round(n, a)` with a traced reason; `miller_rabin(n, rounds, rng)`.

> **Method (one round).** $n - 1 = 2^s d$. $x = a^d \bmod n$. Pass if $x = 1$ or $x = n-1$. Otherwise square up to $s - 1$ times: $n - 1$ means pass, 1 means composite. If $n - 1$ never shows up: composite.

Reason: modulo a prime, 1 has only the square roots $\pm1$, so reaching 1 from anything else exposes a composite.

> **Example (prime).** $n = 37$, $a = 2$: $36 = 2^2\cdot9$; $2^9 \equiv 31$, then $31^2 \equiv 36 = n - 1$: pass.

> **Example (Carmichael).** $n = 561$, $a = 2$: $560 = 2^4\cdot35$; chain $263, 166, 67, 1$. The value 67 squares to 1 without being $\pm1$: composite, although Fermat base 2 passes.

> **Rule (error bound).** At most a quarter of bases are strong liars, so $k$ independent random rounds let a composite through with probability $\le 4^{-k}$ (10 rounds: about $10^{-6}$).

**Strong pseudoprimes:** list composites below $10^4$ passing base 2 (the first is $2047 = 23\cdot89$). Every strong pseudoprime is a Fermat pseudoprime, not conversely; one fixed base is therefore not enough.

## Generators
**Asked:** `generate_probable_prime(bits, rounds, rng, max_attempts)` and `generate_safe_prime(bits, ...)`; inspect how many candidates were needed; try the secure source once.

> **Method.** Loop: odd candidate $\to$ small-prime screen $\to$ Miller-Rabin with fresh random bases $\to$ return or retry (give up after `max_attempts`).

> **Method (safe prime).** Generate a probable prime $q$ of $b-1$ bits, form $p = 2q + 1$, and test $p$ as well; repeat until both pass.

> **Example.** $q = 11$ gives $p = 23$, prime: safe. $q = 13$ gives $p = 27 = 3^3$: rejected, so a prime $q$ is not enough.

## Further practice
- Compare Fermat and Miller-Rabin on $(15,4)$, $(341,2)$, $(561,2)$, $(2047,2)$.
- Measure the fraction of passing bases for small composites (experiment, not a proof of the $1/4$ bound).
- Time trial division vs Miller-Rabin as sizes grow; validate generator outputs (bit length, oddness, primality on small sizes).
- Cross-check with SageMath (`is_prime`, `is_pseudoprime`, `random_prime`) and `openssl prime`.

## Report
State the candidate construction, screens and tests run, independent checks on small inputs, the error bound with its assumptions, and what is not covered (randomness quality, side channels, production standards). Say "probable prime", not "prime".

## Methods
- Odd $b$-bit candidate: set top and bottom bits; expect about $b\ln2/2$ tries.
- Trial division and sieve as exact references and cheap screens.
- Fermat round: witness proves composite; liars and Carmichael numbers fool it.
- Korselt's criterion for Carmichael numbers.
- Miller-Rabin: $n - 1 = 2^s d$, chain of squares, look for $\pm1$; error $\le 4^{-k}$.
- Generate-and-test loop; safe prime test both $q$ and $2q + 1$.
