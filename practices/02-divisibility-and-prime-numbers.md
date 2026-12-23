# 02 - Divisibility and Prime Numbers

> Summary of exercise sheet 02 of Applications of Discrete Models. Not official material.

This class builds integer-structure tools in Python - divisors, primality, factorization, divisor functions, sieves - and checks each against a slow reference or SageMath built-ins (`is_prime`, `prime_range`, `prime_pi`, `factor`).

> **Definition.** $d \mid n$ iff $n = dk$ for some integer $k$. In code: `n % d == 0`, but treat $d = 0$ separately ($0 \mid n$ only for $n = 0$).

## Transitivity check
**Asked:** for $a, b, c \in [1, 100]$, verify "$`a \mid b`$ and $b \mid c$ $\Rightarrow$ $a \mid c$" and count triples meeting the premise.

**Method:** three nested loops; skip early when $a \nmid b$; for each passing triple assert $a \mid c$. (If $b = ak$ and $c = bl$ then $c = a(kl)$.)

## Divisors by pairs
**Asked:** `positive_divisors(n)` testing candidates only up to `isqrt(n)`, sorted, no duplicate square root.

> **Method.** Divisors come in pairs $(d, n/d)$ with the smaller one $\le \sqrt n$. Loop $d = 1..\lfloor\sqrt n\rfloor$, add both $d$ and $n/d$ to a set, sort.

> **Example.** $n = 60$, $d \le 7$: pairs $(1,60), (2,30), (3,20), (4,15), (5,12), (6,10)$ - twelve divisors.

## Trial-division primality
**Asked:** `is_prime_trial(n)`: handle $n < 2$, treat 2 apart, then only odd candidates up to `isqrt(n)`.

> **Rule.** A composite $n$ has a factor $\le \sqrt n$, so no divisor up to $\lfloor\sqrt n\rfloor$ means prime.

> **Example.** $143$: $\lfloor\sqrt{143}\rfloor = 11$; test $3, 5, 7, 9, 11$; $11 \mid 143$ ($= 11\cdot13$), so composite.

## Factorization
**Asked:** `factor_trial(n)` returning `(prime, exponent)` pairs.

> **Method.** For $d = 2, 3, 5, 7, \dots$ while $d^2 \le n$: divide out $d$ as often as possible and record the count. Whatever remains above 1 is one last prime.

> **Example.** $252$: $252 \to 126 \to 63$ (two 2s), $63 \to 21 \to 7$ (two 3s), then $5^2 > 7$, leftover 7. So $252 = 2^2\cdot 3^2\cdot 7$.

Every recorded $d$ is prime because all smaller primes were already removed.

## Divisor functions
> **Formula.** For $n = \prod p_i^{e_i}$: $\tau(n) = \prod (e_i + 1)$ and $\sigma(n) = \prod \frac{p_i^{e_i+1} - 1}{p_i - 1}$.

**Asked:** both from the factorization and from the definition (count / sum of `positive_divisors`), and compare for $n \le 500$.

> **Example.** $60 = 2^2\cdot3\cdot5$: $\tau = 3\cdot2\cdot2 = 12$, $\sigma = 7\cdot4\cdot6 = 168$, which matches adding the twelve divisors.

**Odd $\tau$:** list $n \le 500$ with odd $\tau(n)$ and compare with the squares. Divisors pair off except when $d = n/d$, so $\tau(n)$ is odd exactly for perfect squares (e.g. $\tau(49) = 3$).

**Perfect numbers:** aliquot sum $s(n) = \sigma(n) - n$; $n$ is perfect if $s(n) = n$, amicable pairs satisfy $s(a) = b$, $s(b) = a$. Up to $10^4$ the perfect numbers are 6, 28, 496, 8128; 220 and 284 form an amicable pair.

> **Example.** $496 = 2^4\cdot 31$: $\sigma = 31\cdot 32 = 992 = 2\cdot 496$, so $s(496) = 496$.

## Sieve of Eratosthenes
**Asked:** `sieve(n)` for all primes $\le n$, and an `odd_sieve(n)` that stores only odd candidates.

> **Method.** Mark $2..n$ as candidates. For each still-marked $p \le \sqrt n$, unmark $p^2, p^2 + p, \dots$ (smaller multiples were hit by smaller primes). The survivors are prime.

> **Example.** $n = 20$: $p = 2$ removes the even numbers from 4; $p = 3$ removes 9, 15; $\lfloor\sqrt{20}\rfloor = 4$, stop. Left: 2, 3, 5, 7, 11, 13, 17, 19.

**Odd-only sieve:** index $i$ stands for the value $2i + 3$ (value $v \mapsto (v-3)/2$), cross out with step $2p$, then prepend 2. Half the memory. Example: 11 sits at index 4.

Correctness: every crossed number is a proper multiple of a prime (composite); every composite $m$ has a smallest prime factor $p$ with $p^2 \le m$, so it gets crossed. Optional: a mod-30 wheel keeps only residues $1, 7, 11, 13, 17, 19, 23, 29$.

## Further practice
- **Twin primes below 600:** take `set(sieve(600))` and keep $p$ with $p + 2$ also in it. Below 100 there are 8 pairs, from $(3,5)$ to $(71,73)$.
- **Prime counting:** compare $\pi(x)$ (length of the sieve) with $x/\ln x$ for $x = 10, \dots, 10^5$. E.g. $\pi(50) = 15$ vs $50/\ln 50 \approx 12.8$; the ratio tends to 1.
- **Factoring a product:** multiplying $p = 1009$, $q = 1013$ is instant; trial division recovers them but needs about $\sqrt N/2$ tests - fine for toys, hopeless for RSA sizes. This shows the asymmetry, not real security.

## Methods
- Divisibility via `%`, guarding $d = 0$.
- Divisor pairs: search only up to $\lfloor\sqrt n\rfloor$.
- Trial division primality: 2, then odd candidates up to $\sqrt n$.
- Factorization by stripping each prime fully; leftover $> 1$ is prime.
- $\tau$, $\sigma$ from exponents; $\tau$ odd iff square; aliquot sum for perfect/amicable.
- Sieve from $p^2$; odd-only indexing $v = 2i + 3$.
- Verify against a naive version or SageMath; state cost and limits.
