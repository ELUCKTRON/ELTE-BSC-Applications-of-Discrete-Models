# 05 - Modular Exponentiation, Orders and Discrete Logarithms

> Summary of exercise sheet 05 of Applications of Discrete Models. Not official material.

This class implements modular powers three ways, Euler's totient, orders, primitive roots and two discrete-log algorithms, then plays with a Diffie-Hellman toy and a modular random-number generator. Results are compared with `pow(a, n, m)` and SageMath.

## Three ways to compute $a^n \bmod m$
**Asked:** `mod_power_end` (multiply $n$ times, one remainder at the end), `mod_power_reduce` (reduce inside the loop), `binary_digits(n)` (lowest bit first, `[0]` for 0), and `fast_mod_power` (square-and-multiply without `pow`); also a trace, an operation count and a timing on safe sizes.

> **Rule.** You may reduce the base and every intermediate product mod $m$; you may not reduce the exponent mod $m$.

> **Method (square-and-multiply).** `r = 1 % m; b = a % m`; while $n > 0$: if $n$ is odd, `r = r*b % m`; then `b = b*b % m`, `n //= 2`. Invariant: $r\cdot b^{n} \equiv a^{n_0}$. At most about $2\log_2 n$ multiplications.

> **Example.** $5^{11} \bmod 13$, $11 = 1011_2$ (bits low to high 1,1,0,1). Bases: $5, 12, 1, 1$. Result: $5 \to 5\cdot12 = 60 \equiv 8 \to$ skip $\to 8\cdot1 = 8$. So $5^{11} \equiv 8$.

## Euler's totient
**Asked:** `phi_definition(n)` (count $0 \le a < n$ with $\gcd(a,n) = 1$, $\varphi(1) = 1$) and `phi_factor(n)` from the distinct prime factors using integers only; then explore $\sum_{d \mid n}\varphi(d)$.

> **Method.** Start with `result = n`; for each distinct prime $p \mid n$ do `result -= result // p` (this is $\varphi(n) = n\prod(1 - 1/p)$ without floats).

> **Example.** $84 = 2^2\cdot3\cdot7$: $84 \to 42 \to 28 \to 24$, so $\varphi(84) = 24$.

> **Property (found experimentally).** $\sum_{d \mid n}\varphi(d) = n$. E.g. $n = 12$: $1+1+2+2+2+4 = 12$.

## Reducing the exponent with Euler
**Asked:** `power_using_euler(a,n,m)`: refuse non-units (`ValueError`), else reduce base mod $m$, exponent mod $\varphi(m)$, then call the fast power.

> **Theorem (Euler / Fermat).** $\gcd(a,m) = 1 \Rightarrow a^{\varphi(m)} \equiv 1$, hence $a^n \equiv a^{n \bmod \varphi(m)}$. For a prime $p$: $a^{p-1} \equiv 1$ and $a^{-1} \equiv a^{p-2}$.

> **Example.** $3^{100} \bmod 14$: $\varphi(14) = 6$, $100 \bmod 6 = 4$, $3^4 = 81 \equiv 11$.

## Multiplicative order
**Asked:** `multiplicative_order_brute` (multiply until 1, at most $\varphi(m)$ steps) and `multiplicative_order` testing only divisors of $\varphi(m)$.

> **Rule.** $`a^k \equiv 1 \iff \mathrm{ord}_m(a) \mid k`$, and $`\mathrm{ord}_m(a) \mid \varphi(m)`$. So the order is the smallest divisor $d$ of $\varphi(m)$ with $a^d \equiv 1$.

> **Example.** Mod 13, $\varphi = 12$, divisors $1, 2, 3, 4, 6, 12$. For $a = 3$: $3, 9, 27 \equiv 1$, so $`\mathrm{ord}_{13}(3) = 3`$.

## Primitive roots
**Asked:** `is_primitive_root(g, p)` using the prime divisors of $p - 1$, and `primitive_roots(p)` listing all of them (mod 11: 2, 6, 7, 8).

> **Method.** $g$ is a primitive root mod prime $p$ iff $g^{(p-1)/q} \not\equiv 1$ for every prime $q \mid p - 1$.

> **Example.** $p = 13$, $p - 1 = 12$, test exponents $6$ and $4$. $g = 2$: $2^6 \equiv 12$, $2^4 \equiv 3$, so primitive. $g = 3$: $3^6 \equiv 1$, not primitive.

## Discrete logarithms
**Asked:** `discrete_log_linear(g, h, p)` (least exponent or `None`) and `discrete_log_bsgs` with a dictionary of baby steps and the giant factor from `pow(g, -M, p)`; verify before returning; compare running times; solve a supplied 11-digit case.

> **Method (linear).** Walk $g^0, g^1, \dots, g^{r-1}$ and return the first exponent hitting $h$; `None` if $h$ is not in $\langle g\rangle$. Cost $O(r)$.

> **Method (baby-step giant-step).** $M = \lceil\sqrt r\rceil$. Store $g^j \mapsto j$ for $j < M$. For $i = 0, 1, \dots$ compute $`h\,(g^{-M})^i`$; on a hit $x = iM + j$. Time and memory $O(\sqrt r)$.

> **Example.** $2^x \equiv 11 \pmod{13}$, $r = 12$, $M = 4$. Baby steps $1, 2, 4, 8$. $g^{-4} = 3^{-1} = 9$. Giant: $i = 0$: 11 (no); $i = 1$: $99 \equiv 8$ = baby step $j = 3$. So $x = 7$; check $2^7 = 128 \equiv 11$.

For the large case linear search would need billions of steps, while BSGS needs a table of about $10^5$ entries - workable, but far costlier than one exponentiation. A random target built from a known exponent makes the test reproducible.

## Further practice
- **Diffie-Hellman toy:** return $A = g^a$, $B = g^b$ and both shared values, asserting they agree. E.g. $p = 13$, $g = 2$, $a = 5$, $b = 4$: $A = 6$, $B = 3$, and $6^4 \equiv 3^5 \equiv 9$. No authentication or validation here.
- **MINSTD generator:** `minstd_next(x)` returns $`48271\,x \bmod (2^{31}-1)`$ for $0 < x < 2^{31}-1$; `bit_statistics` counts zeros/ones in each of the 31 bit positions. Balanced counts are necessary but say nothing about cryptographic suitability; the sequence is fully determined by the seed.

## Report
Pick one function; state the problem and why the direct way fails, the model (residues, units, orders), the main loop and its stop condition, comparisons with built-ins and edge cases, cost, and limits. Verify a discrete log by exponentiating it back.

## Methods
- Reduce after every product; square-and-multiply in $O(\log n)$.
- $\varphi(n)$ via `result -= result // p` over distinct primes.
- Exponent reduction mod $\varphi(m)$ only for units.
- Order: smallest divisor $d$ of $\varphi(m)$ with $a^d = 1$.
- Primitive root: $g^{(p-1)/q} \ne 1$ for all prime $q \mid p-1$.
- Discrete log by linear search $O(r)$ or baby-step giant-step $O(\sqrt r)$.
