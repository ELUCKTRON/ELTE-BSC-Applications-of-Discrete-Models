# 03 - GCD, Bezout Coefficients and the Extended Euclidean Algorithm

> Summary of exercise sheet 03 of Applications of Discrete Models. Not official material.

This class implements several gcd/lcm algorithms, the extended Euclidean algorithm and solvers for $ax + by = c$, each tested against Python's `math.gcd`/`lcm` or SageMath's `xgcd`. Conventions throughout: $\gcd(a,0) = |a|$, $\gcd(0,0) = 0$, $\mathrm{lcm}(a,0) = 0$, signs ignored.

## GCD and LCM from factorizations
**Asked:** `gcd_via_factors` and `lcm_via_factors` using prime-exponent pairs; handle zero before factoring.

> **Method.** Factor both; gcd multiplies the primes present in both with the smaller exponent, lcm multiplies all primes with the larger exponent.

> **Example.** $84 = 2^2\cdot3\cdot7$, $90 = 2\cdot3^2\cdot5$: $\gcd = 2\cdot3 = 6$, $\mathrm{lcm} = 2^2 3^2\cdot5\cdot7 = 1260$; check $6\cdot1260 = 7560 = 84\cdot90$.

Correct but slow: factoring dominates the cost.

## Three Euclid variants
**Asked:** `gcd_by_subtraction`, `recursive_gcd`, `euclidean_gcd` (loop with parallel assignment), plus a trace of quotients and remainders.

> **Rule.** $\gcd(a,b) = \gcd(a - b, b)$ (subtraction form) and $\gcd(a,b) = \gcd(b, a \bmod b)$ (remainder form).

> **Method.** Take absolute values first. Subtraction: while $a \ne b$, subtract the smaller from the larger. Remainder: `while b: a, b = b, a % b`; recursion base case $b = 0$.

> **Example.** Subtraction for $(45, 12)$: $33, 21, 9$ vs 12, then $(9, 3) \to (6, 3) \to (3, 3)$, gcd 3. Remainder for $(84, 36)$: $(36, 12) \to (12, 0)$, gcd 12.

Subtraction is very slow when the inputs are unbalanced; the remainder form needs only $O(\log)$ steps.

## LCM from GCD and gcd of a list
**Asked:** `lcm_from_gcd` (divide before multiplying) and `gcd_list` (empty list gives 0).

> **Method.** $\mathrm{lcm}(a,b) = |a| / \gcd(a,b)\cdot|b|$; fold the two-argument gcd over the list starting from 0, since $\gcd(0, n) = |n|$.

> **Example.** $\mathrm{lcm}(84, 36) = 84/12\cdot36 = 252$. List $[18, 24, 40]$: $0 \to 18 \to 6 \to 2$.

## Extended Euclidean algorithm
**Asked:** `extended_gcd(a,b)` returning $(d, x, y)$ with $d = \gcd(a,b) = ax + by$, including zero and negative inputs, plus a row-by-row trace that checks the invariant at every step.

> **Method (EEA).** Start rows $(a,1,0)$ and $(b,0,1)$. Each step takes $q = \lfloor r_{old}/r\rfloor$ and applies $new = old - q\cdot current$ to all three components. Stop when the remainder is 0; fix the sign if $d < 0$.

> **Example.** $(99, 78)$: rows $(99,1,0)$, $(78,0,1)$, $(21,1,-1)$, $(15,-3,4)$, $(6,4,-5)$, $(3,-11,14)$, then 0. So $3 = 99\cdot(-11) + 78\cdot 14 = -1089 + 1092$.

> **Rule (invariant).** Every row satisfies $r = ax + by$, because it is a combination of two rows that already do.

## Linear Diophantine equations
**Asked:** `one_diophantine_solution(a,b,c)` (or `None`), `consecutive_solutions` for $k = 0..n-1$, and `nonnegative_solutions` computed from bounds on $k$ rather than brute force (including a 16-digit example).

> **Method.** $d = \gcd(a,b)$; if $d \nmid c$ there is no solution. Otherwise scale the EEA coefficients by $c/d$ to get $(x_0, y_0)$; all solutions are $`(x_0 + k\,b/d,\ y_0 - k\,a/d)`$.

> **Method (non-negative).** $x \ge 0$ gives $k \ge \lceil -x_0 d/b\rceil$, $y \ge 0$ gives $k \le \lfloor y_0 d/a\rfloor$; list the $k$ in between (possibly none).

> **Example.** $21x + 15y = 99$: $d = 3 \mid 99$, $3 = 21(-2) + 15(3)$, scale by 33: $(-66, 99)$. General: $x = -66 + 5k$, $y = 99 - 7k$. Then $k \ge 13.2$ and $k \le 14.1$, so only $k = 14$: $(4, 1)$, and $84 + 15 = 99$.

Edge case $a = b = 0$: solvable only if $c = 0$. Also, $21x + 15y = 9$ has integer solutions but no non-negative ones.

## Further practice: timing
Build $a = pq$, $b = pr$ from random primes so the gcd is known to be $p$, and time the factor-based, subtraction and remainder methods as the primes grow (and with a tiny $r$ for unbalanced inputs). Expected: factoring cost explodes, subtraction suffers on unbalanced inputs, Euclid stays fast. Report input shape and method, not a single timing.

## Report
For one implementation: the question it answers, the model (divisibility or linear equation), the state and invariant, tests and edge cases, and why it is correct, how it scales, and what testing cannot prove. For the EEA include a trace and check $d = ax + by$ exactly.

## Methods
- Factor-based gcd/lcm: min/max exponents (needs factoring).
- Subtraction Euclid: correct, slow when unbalanced.
- Remainder Euclid (recursive or loop): $\gcd(a,b) = \gcd(b, a \bmod b)$.
- $\mathrm{lcm} = |a|/\gcd\cdot|b|$; gcd of a list by folding from 0.
- EEA with invariant $r = ax + by$.
- Diophantine: check $d \mid c$, scale, step by $(b/d, -a/d)$, bound $k$ for $x, y \ge 0$.
