# 04 - Congruences, Modular Inverses and the Chinese Remainder Theorem

> Summary of exercise sheet 04 of Applications of Discrete Models. Not official material.

This class works with remainders: residue classes, linear congruences, inverses, the general Chinese remainder theorem, and a weighted checksum. Each solver is checked against a brute-force version or SageMath (`solve_mod`, `crt`).

> **Definition.** For $m > 0$: $a \equiv b \pmod m \iff m \mid (a - b) \iff a \bmod m = b \bmod m$. Python's `%` returns a value in $0..m-1$ even for negative inputs.

Example (24-hour clock): $18 + 10 = 28 \equiv 4 \pmod{24}$.

## Congruence predicate and residue classes
**Asked:** `congruent(a,b,m)` (reject $m \le 0$), `compute_residue_classes(numbers, m)` (bucket $r$ holds inputs $\equiv r$, order kept, input untouched), `is_complete_residue_system(values, m)`.

> **Method.** Congruence: `(a - b) % m == 0`. Classes: put each $v$ into bucket `v % m`. Complete system: exactly $m$ values whose sorted remainders are $0, 1, \dots, m-1$.

> **Example.** $`\{8, -3, 6, 11\}`$ mod 4 gives remainders $0, 1, 2, 3$: complete. $`\{0, 1, 2, 4\}`$ repeats class 0 and misses 3: not complete.

## Units, zero divisors, cancellation
Sums and products may be reduced at any time. Division is different:

> **Rule.** $a$ is a unit mod $m$ (has $x$ with $ax \equiv 1$) iff $\gcd(a,m) = 1$. Then multiplying by $a$ permutes the residues and $ca \equiv cb \Rightarrow a \equiv b$ is allowed.

> **Warning.** Cancelling a non-unit is wrong: $3\cdot 2 \equiv 3\cdot 6 \pmod{12}$, yet $2 \not\equiv 6$. Mod 12 the units are $1, 5, 7, 11$; every other nonzero residue is a zero divisor.

## Linear congruences
**Asked:** a brute-force solver (try $x = 0..m-1$) and an EEA-based solver returning all solutions in $0..m-1$, tested against each other and on a 12-digit modulus where brute force is hopeless.

> **Rule.** With $g = \gcd(a,m)$: $ax \equiv b \pmod m$ is solvable iff $g \mid b$, and then it has exactly $g$ solutions mod $m$, spaced $m/g$ apart.

> **Method.** Divide $a, b, m$ by $g$; invert $a/g$ modulo $m/g$ with the EEA; $x_0 = (a/g)^{-1}(b/g) \bmod m/g$; output $`x_0 + k\,m/g`$ for $k = 0..g-1$.

> **Example.** $6x \equiv 4 \pmod{10}$: $g = 2 \mid 4$; reduce to $3x \equiv 2 \pmod 5$; $3^{-1} = 2$, so $x \equiv 4 \pmod 5$; solutions $`\{4, 9\}`$ ($24 \equiv 54 \equiv 4$).

## Modular inverse
**Asked:** `inverse_mod_bruteforce` and `inverse_mod_eea` (one EEA call), `None` if no inverse; compare timings for $m = 10, 100, \dots, 10^6$ (linear vs logarithmic).

> **Method.** Run the EEA on $(a \bmod m, m)$. If the gcd is not 1, return `None`; else $1 = ax + my$ and the inverse is $x \bmod m$.

> **Example.** $7^{-1} \bmod 26$: $26 = 3\cdot7 + 5$, $7 = 5 + 2$, $5 = 2\cdot2 + 1$; back-substituting gives $1 = 3\cdot26 - 11\cdot7$, so $7^{-1} \equiv -11 \equiv 15$ ($7\cdot15 = 105 = 4\cdot26 + 1$).

## Chinese remainder theorem
**Asked:** `crt_pair(a,b,m,n)` returning the least solution and its modulus, or `None`; `crt_list` folding pairs; no SageMath `crt` in the implementation.

> **Theorem (general CRT).** $x \equiv a \pmod m$, $x \equiv b \pmod n$ is solvable iff $g = \gcd(m,n) \mid b - a$; then the solution is one class modulo $\mathrm{lcm}(m,n) = mn/g$.

> **Method.** EEA gives $mp + nq = g$. Put $`t = \frac{b-a}{g}\,p \bmod \frac{n}{g}`$ and $x = (a + mt) \bmod \mathrm{lcm}$. For a list, start from $x \equiv 0 \pmod 1$ and merge one congruence at a time; stop on the first incompatible pair.

> **Example.** $x \equiv 3 \pmod 4$, $x \equiv 5 \pmod 6$: $g = 2 \mid 2$, so solvable mod 12; $x = 11$. But $x \equiv 1 \pmod 4$, $x \equiv 4 \pmod 6$ fails since $2 \nmid 3$.

> **Example (list).** $x \equiv 1 \pmod 4$, $2 \pmod 5$, $3 \pmod 7$: first two give $17 \pmod{20}$; $17 \equiv 3 \pmod 7$ already, so $x \equiv 17 \pmod{140}$.

## Weighted checksum
**Asked:** validate a 24-digit (or zero-padded 16-digit) identifier whose digits, weighted cyclically by $1, 3, 7, 9$, sum to $0 \bmod 10$; repair one known wrong position first by trying 10 digits, then by solving a congruence.

> **Method (repair).** Let $w$ be the weight at the bad position and $R$ the weighted sum of the other digits. Solve $`w\,d \equiv -R \pmod{10}`$: $`d = -R\,w^{-1} \bmod 10`$. All four weights are units mod 10, so the digit is unique.

> **Example.** Toy digits $2, 5, d, 1$ with weights $1, 3, 7, 9$: $R = 2 + 15 + 9 = 26$, need $7d \equiv -26 \equiv 4$; $7^{-1} = 3$, so $d = 12 \bmod 10 = 2$; check $26 + 14 = 40$.

Because the weights are invertible, any single wrong digit is detected; this is error detection, not authentication.

## Further practice
- **Primes in one class:** count primes $\le 2.8\cdot10^6$ with $p \equiv 7 \pmod{235}$ by stepping $7, 242, 477, \dots$ instead of testing every integer.
- **Earlier Diophantine problems:** count non-negative solutions of $47x + 49y = 100000$ via bounds on $k$; a three-variable price problem reduces by substitution to one free variable with a finite range.
- **Fast modular exponentiation:** binary method with reduction after every product. E.g. $5^6 \bmod 7$: bits $0,1,1$; squares $5, 4, 2$; result $4\cdot 2 = 8 \equiv 1$.

## Methods
- Congruence test via `(a - b) % m == 0`; residue buckets via `v % m`.
- Unit iff $\gcd(a,m) = 1$; cancel only units.
- $ax \equiv b$: check $g \mid b$, reduce by $g$, invert, list $g$ solutions.
- Inverse from the EEA coefficient of $a$, reduced mod $m$.
- General CRT: compatibility $\gcd(m,n) \mid b - a$, merge to modulus $\mathrm{lcm}$, fold over lists.
- Checksum repair: isolate the unknown digit and multiply by the weight's inverse.
- Step through a residue class instead of scanning all integers.
