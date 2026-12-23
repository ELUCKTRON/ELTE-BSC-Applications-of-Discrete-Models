# 05 - Modular Exponentiation, Orders and Discrete Logarithms

> Summary of lecture 05 of Applications of Discrete Models. Not official material.

## The problem: huge powers, small answers
Computing something like $7^{2000000} \bmod 23$ by first building the power would need an integer with over a million digits, while the answer is just one of 23 residues. Such powers are everywhere in primality tests, RSA, signatures and Diffie-Hellman, so we want to stay inside $`\{0,\dots,m-1\}`$ the whole time.

## Reducing along the way
> **Rule.** If $a \equiv b \pmod m$ then $a^n \equiv b^n \pmod m$. So $a^n \bmod m = (a \bmod m)^n \bmod m$, and you may reduce after every multiplication.

> **Mistake.** The exponent may *not* be reduced mod $m$: $5^{10} \equiv 2 \pmod 7$, but $5^{10 \bmod 7} = 5^3 \equiv 6$. Exponents reduce mod $\varphi(m)$, and only for units (see below).

Three ways to get $a^n \bmod m$: build $a^n$ (huge numbers), multiply $n-1$ times with reduction (small numbers but $n$ steps), or use the binary digits of $n$ (small numbers and about $\log_2 n$ steps).

## Square-and-multiply
Write $n$ in binary; then $a^n$ is the product of those $a^{2^i}$ whose bit is 1, and $a, a^2, a^4, \dots$ come from repeated squaring.

> **Example.** $`13 = (1101)_2 = 8+4+1`$. Mod 17: squares of 3 are $3, 9, 13, 16$; bits 1,0,1,1 pick $3, 13, 16$, and $3\cdot 13\cdot 16 \equiv 12$. So $3^{13} \equiv 12 \pmod{17}$.

```
def power_mod(a, n, m):
    result, base = 1 % m, a % m
    while n > 0:
        if n % 2 == 1:
            result = result * base % m
        base = base * base % m
        n //= 2
    return result
```

> **Property (loop invariant).** $\text{result}\cdot\text{base}^{n} \equiv a_0^{n_0} \pmod m$ at the start of every loop; when $n = 0$ the result is the answer.

Cost: at most $2\lfloor\log_2 n\rfloor + 2$ modular multiplications, i.e. $O(\log n)$. Python's `pow(a, n, m)` does exactly this.

## Units and Euler's totient
> **Definition.** The units mod $m$ are $`\mathbb{Z}_m^* = \{a : 0 \le a < m,\ \gcd(a,m) = 1\}`$; a reduced residue system picks one representative of each unit class. $`\varphi(m) = |\mathbb{Z}_m^*|`$.

Example: modulo 6, both $`\{1,5\}`$ and $`\{-1,1\}`$ are reduced residue systems; $\varphi(10) = 4$ (namely 1, 3, 7, 9), $\varphi(p) = p-1$ for a prime $p$.

> **Formula (totient).** For $m = \prod p_i^{e_i}$: $\varphi(m) = m\prod_{p\mid m}\left(1 - \frac1p\right) = \prod p_i^{e_i - 1}(p_i - 1)$.

Why: each prime factor $p$ knocks out a $1/p$ share of the numbers; inclusion-exclusion combines these. Example: $\varphi(600) = 600\cdot\frac12\cdot\frac23\cdot\frac45 = 160$.

## Multiplicative order
> **Definition.** For $\gcd(a,m) = 1$, $`\mathrm{ord}_m(a)`$ is the smallest $r > 0$ with $a^r \equiv 1 \pmod m$.

It exists because there are finitely many units, so powers repeat, and $a$ can be cancelled. Example: $4^1, 4^2, 4^3 \equiv 4, 2, 1 \pmod 7$, so $`\mathrm{ord}_7(4) = 3`$.

> **Property.** If $`r = \mathrm{ord}_m(a)`$ then $a^k \equiv 1 \iff r \mid k$.

Why: write $k = qr + s$ with $0 \le s < r$; then $a^k \equiv a^s$, and minimality of $r$ forces $s = 0$.

## Euler and Fermat
> **Theorem (Euler).** $\gcd(a,m) = 1 \Rightarrow a^{\varphi(m)} \equiv 1 \pmod m$.

Proof idea: multiplying all units by $a$ just shuffles them, so the product of all units equals $a^{\varphi(m)}$ times itself; cancel the product.

> **Theorem (Fermat's little theorem).** For prime $p$ and $p \nmid a$: $a^{p-1} \equiv 1 \pmod p$; for all $a$: $a^p \equiv a \pmod p$.

> **Rule (exponent reduction).** If $\gcd(a,m) = 1$: $`a^n \equiv a^{\,n \bmod \varphi(m)} \pmod m`$. For prime $p$: $a^{-1} \equiv a^{p-2} \pmod p$.

> **Example.** $137^{138} \bmod 10$: base becomes 7, $\varphi(10) = 4$, $138 \bmod 4 = 2$, so the answer is $7^2 = 49 \equiv 9$.

> **Warning.** For $5^{245} \bmod 25$ Euler does not apply since $\gcd(5,25) \ne 1$; argue directly: any power $\ge 2$ is a multiple of 25, so the result is 0.

> **Theorem (order divides totient).** $`\mathrm{ord}_m(a) \mid \varphi(m)`$; for a prime, $`\mathrm{ord}_p(a) \mid p - 1`$.

## Primitive roots
> **Definition.** $g$ is a primitive root mod prime $p$ if $`\mathrm{ord}_p(g) = p - 1`$; then $g^0, \dots, g^{p-2}$ run through every nonzero residue once.

Example: powers of 2 mod 11 are $1,2,4,8,5,10,9,7,3,6$ - all ten nonzero residues, so 2 is a primitive root. Every prime has one.

> **Rule (primitive root test).** $g$ is primitive mod $p$ iff $g^{(p-1)/q} \not\equiv 1$ for every prime $q \mid p - 1$.

Why: a smaller order is a proper divisor of $p-1$, hence divides some $(p-1)/q$, which would make that test power equal to 1.

## Discrete logarithms
> **Definition.** $x$ is a discrete log of $h$ to base $g$ mod $m$ if $g^x \equiv h$; the least such $x \ge 0$ is written $`\mathrm{ind}_g h`$.

Example: $3^2 = 9 \equiv 4 \pmod 5$, so $`\mathrm{ind}_3 4 = 2`$. A solution exists only if $h$ is among the powers of $g$; it is unique modulo $\mathrm{ord}(g)$.

- **Linear search:** walk through $g^0, g^1, \dots$ until $h$ appears; up to $r$ steps for order $r$.
- **Baby-step giant-step:** let $M = \lceil\sqrt r\rceil$ and $x = iM + j$. Store the baby steps $g^j$ ($0 \le j < M$), then compute $`h\,(g^{-M})^i`$ for $i = 0, 1, \dots$ until one matches. Time and memory $O(\sqrt r)$.

> **Example.** $2^x \equiv 8 \pmod{13}$, order 12, $M = 4$: baby steps $1,2,4,8$; already $h = 8 = g^3$, so $x = 3$.

Key contrast: exponentiation costs $O(\log r)$, the best generic inversion $O(\sqrt r)$. For well-chosen large groups this gap is what makes cryptography work (some groups have faster special attacks).

## Applications
- **Diffie-Hellman preview:** publish $A = g^a$, $B = g^b \bmod p$; both sides get $g^{ab}$ as $B^a = A^b$. An eavesdropper must solve a discrete log.
- **Modular PRNG:** $`x_{n+1} = 48271\,x_n \bmod (2^{31}-1)`$ is cheap and looks random, but it is deterministic and predictable - fine for simulation, never for secret keys. Passing a bit-balance test says nothing about cryptographic security.

## In one minute
- Square-and-multiply: $O(\log n)$ steps, reduce after each one, but never the exponent mod $m$.
- $\varphi(m)$ counts units; $\varphi(m) = m\prod(1 - 1/p)$.
- Euler: $a^{\varphi(m)} \equiv 1$ for units; Fermat is the prime case; exponents reduce mod $\varphi(m)$.
- $`\mathrm{ord}_m(a)`$ divides every exponent giving 1, in particular $\varphi(m)$.
- Primitive root test: check $g^{(p-1)/q} \ne 1$ for prime factors $q$ of $p-1$.
- Discrete log is the hard inverse; baby-step giant-step needs $O(\sqrt r)$.
