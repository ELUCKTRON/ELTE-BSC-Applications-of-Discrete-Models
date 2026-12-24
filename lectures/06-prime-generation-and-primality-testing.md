# 06 - Prime Generation and Primality Testing

> Summary of lecture 06 of Applications of Discrete Models. Not official material.

## How large primes are found
RSA and finite-field Diffie-Hellman need big primes, and nobody finds them by checking every divisor. The usual pipeline is:

random odd candidate $\to$ cheap small-prime filter $\to$ probable-prime test $\to$ accept, or draw again.

Two words carry weight. *Random*: predictable candidates mean predictable keys. *Probable*: a failed test proves compositeness, but passing only means no tested base exposed the number. Classroom code is for learning; real systems use vetted libraries and standard parameters.

## Candidates and how many to expect
> **Definition.** $p > 1$ is prime if its only positive divisors are 1 and $p$; any other $n > 1$ is composite.

A $b$-bit number lies in $[2^{b-1}, 2^b)$. To build an odd $b$-bit candidate, draw $b$ random bits, then force the top bit to 1 (exact length) and the lowest bit to 1 (odd).

> **Rule (prime density).** Near $x$, a random integer is prime with probability about $1/\ln x$, a random odd one about $2/\ln x$; so expect about $\ln x / 2 \approx b\ln 2/2$ odd candidates.

> **Example.** For 256-bit numbers: $\ln x \approx 256\cdot 0.693 \approx 177$, so roughly 89 odd candidates on average.

Randomness source: a seeded generator (`random`) is good for reproducible experiments; secret material needs an unpredictable source (`secrets`, i.e. the operating system).

## Trial division
> **Theorem.** A composite $n$ has a prime factor $\le \sqrt n$.

Why: if $n = ab$ with both factors above $\sqrt n$, then $ab > n$. So testing 2 and the odd numbers up to $\lfloor\sqrt n\rfloor$ decides primality exactly. Example: for $n = 221$ test up to 14, and $13 \mid 221$.

The cost grows like $\sqrt n \approx 2^{b/2}$, hopeless for cryptographic sizes. Still useful as a quick pre-filter with a short list of small primes; surviving it proves nothing.

## Fermat test
> **Theorem (Fermat).** $p$ prime, $p \nmid a$ $\Rightarrow$ $a^{p-1} \equiv 1 \pmod p$.

Pick $2 \le a \le n-2$ and compute $a^{n-1} \bmod n$ with fast exponentiation. If it is not 1, $n$ is certainly composite; if it is 1, $n$ only passed this round.

> **Definition.** If composite $n$ satisfies $a^{n-1} \equiv 1$, it is a Fermat pseudoprime to base $a$ and $a$ is a Fermat liar; a base that exposes $n$ is a Fermat witness.

> **Example.** $n = 15$: $4^{14} \equiv 1$ (liar), $2^{14} \equiv 4$ (witness). Also $341 = 11\cdot 31$ passes base 2.

Tip: check $\gcd(a,n)$ first; a value above 1 is directly a factor.

## Carmichael numbers
> **Definition.** A composite $n$ is Carmichael if $a^{n-1} \equiv 1 \pmod n$ for every $a$ coprime to $n$.

> **Theorem (Korselt).** Composite $n$ is Carmichael iff $n$ is square-free and $p - 1 \mid n - 1$ for every prime $p \mid n$.

> **Example.** $561 = 3\cdot 11\cdot 17$, and $2, 10, 16$ all divide 560. Fermat mod each prime factor gives $a^{560} \equiv 1$, and CRT glues these to mod 561.

These numbers fool every coprime Fermat base, so repeating Fermat rounds is not a reliable test.

## Miller-Rabin
> **Lemma.** Mod a prime, $x^2 \equiv 1$ only for $x \equiv \pm 1$ (since $`p \mid (x-1)(x+1)`$).

Composite moduli can have other roots: $3^2 \equiv 1 \pmod 8$. Finding such a root proves $n$ composite.

Write $n - 1 = 2^s d$ with $d$ odd (e.g. $560 = 2^4\cdot 35$). Look at the squaring chain $x_0 = a^d$, $x_{i+1} = x_i^2 \bmod n$.

> **Property.** If $n$ is prime and $n \nmid a$, then $x_0 = 1$ or some $x_i = -1$ for $0 \le i < s$.

Why: the chain ends at 1 by Fermat; the first entry equal to 1 must be preceded by $\pm1$, and it cannot be $+1$.

One round, for odd $n > 3$ and base $2 \le a \le n-2$:

1. If $\gcd(a,n) > 1$: composite.
2. Compute $x = a^d \bmod n$. If $x = 1$ or $x = n-1$: pass.
3. Square up to $s-1$ times: reaching $n-1$ means pass, reaching 1 means composite.
4. If $n-1$ never appears: composite.

> **Definition.** A composite passing a round with base $a$ is a strong pseudoprime to base $a$; $a$ is a strong liar, otherwise a strong witness.

> **Example.** $341$: $340 = 2^2\cdot 85$; $2^{85} \equiv 32$, $32^2 \equiv 1$. Since $32 \ne \pm1$ is a square root of 1, Miller-Rabin rejects 341, which Fermat accepted.

> **Rule (error bound).** At most $1/4$ of bases are strong liars, so a fixed composite survives $k$ independent random rounds with probability $\le 4^{-k}$ ($k=10$: about $10^{-6}$; $k=20$: about $10^{-12}$).

> **Warning.** $4^{-k}$ bounds the chance that a *given composite* passes; it is not the probability that an accepted number is prime, and it assumes fresh, uniform, independent bases.

## Probable-prime generator and safe primes
1. Draw an odd $b$-bit candidate.
2. Reject it if a small prime divides it (unless it is that prime).
3. Run $k$ Miller-Rabin rounds with fresh bases.
4. Return it if all pass; otherwise start over.

> **Definition.** $p$ is a safe prime if $p = 2q + 1$ with $q$ prime (e.g. $23 = 2\cdot 11 + 1$).

Generate $q$ first, then test $p = 2q+1$ as well - $q$ being prime says nothing about $p$. Safe primes give a large prime-order subgroup, which is why standardized Diffie-Hellman groups use them. Tools such as SageMath (`is_prime`, `random_prime`) or `openssl prime -generate -bits 64` help with checking.

## Writing an assessment
State how candidates are built (bits, oddness), which filters and tests ran, how results were cross-checked on small inputs (e.g. against trial division), the error bound with its assumptions, and what is *not* shown (randomness quality, side channels, production parameter rules).

## In one minute
- Generate random odd $b$-bit numbers; about $b\ln2/2$ tries per prime.
- Trial division is exact but $O(\sqrt n)$; use it only as a cheap small-prime filter.
- Fermat test: failing proves composite; passing proves nothing; Carmichael numbers fool it.
- Miller-Rabin uses $n-1 = 2^s d$ and the fact that $\pm1$ are the only roots of 1 mod a prime.
- $k$ random Miller-Rabin rounds: a composite survives with probability $\le 4^{-k}$.
- Safe prime: $p = 2q + 1$ with both prime; test both.
- Use `secrets`, not seeded `random`, for anything secret.
