# 01 - Discrete Representations and Computational Tools

> Summary of exercise sheet 01 of Applications of Discrete Models. Not official material.

This class is a Python/SageMath warm-up around one idea: a non-negative integer can be stored exactly as a list of digits in some base, and arithmetic can be done on those lists. Every exercise is checked by `assert` tests.

## Exact comparisons and divisibility
**Asked:** decide $23^{32}$ vs $32^{23}$ and whether $1234567890$ is divisible by 3, as Booleans.

**Method:** Python integers have arbitrary size, so compare the exact powers with `>`; test divisibility with `n % d == 0`. Avoid floats for exact questions.

> **Example.** `7**20 > 20**7` is `True`; `1001 % 7 == 0` is `True` since $1001 = 7\cdot 143$.

## Ranges and lists
**Asked:** build $[1..10]$, repeat a list five times, count multiples of 3 in $[300, 3000]$, state `len(range(a,b))`.

**Method:** `range(start, stop, step)` excludes `stop`; `list * k` repeats; `len(range(a,b)) = b - a`. Counting multiples of $m$ in $[lo, hi]$: $\lfloor hi/m\rfloor - \lfloor (lo-1)/m\rfloor$.

> **Example.** Multiples of 7 in $[100, 500]$: $71 - 14 = 57$, i.e. `len(range(105, 501, 7))`.

## Slicing and modification
**Asked:** with `L = [1..100]`, read `L[50]`, extract $5, 10, \dots, 95$, zero all even entries, reverse `"Hello"`.

**Method:** indices start at 0, so `L[50]` is the value 51; a slice `L[a:b:s]` picks start, excluded stop, step; `[::-1]` reverses; a list comprehension with a condition rewrites entries.

> **Example.** On `[1..20]`, `L[2::3]` gives $3, 6, 9, \dots, 18$; `"abc"[::-1]` is `"cba"`.

## Small functions
**Asked:** `my_abs`, `thrarity(n)` (label by $n \bmod 3$), and `sum_of_squares(n)` returning the first $(x,y)$ with $x^2 + y^2 = n$ or `None`.

**Method:** use `return` (not `print`); branch on `n % 3`; for sums of squares loop $x$ up to $\sqrt n$ and $y \ge x$, breaking once $x^2 + y^2 > n$.

> **Example.** `sum_of_squares(13)`: $x = 2$, $y = 3$ gives $4 + 9 = 13$; for $n = 7$ no pair exists, so `None`.

## Base-$`b`$ digits
A number is $n = n_0 + n_1 b + \dots + n_{d-1} b^{d-1}$; here the lowest digit is stored first (little-endian).

**Asked:** `number_of_digits`, `digits_from_number`, `number_from_digits` (inverse of each other).

> **Method (digits out).** Repeat `n, d = divmod(n, b)`, appending `d`, until $n = 0$. Return `[0]` for zero. The step count is the number of digits.

> **Method (digits in, Horner).** Go from the most significant digit: `total = total*b + d`.

> **Example.** 45 in base 3: remainders $0, 0, 2, 1$, so `[0,0,2,1]`. Back: $1 \to 1\cdot3+2 = 5 \to 15 \to 45$.

> **Warning.** Do not count digits with a float `log`: at exact powers like 1000 rounding can give the wrong answer. Use repeated division or `bit_length()`.

For base $2^k$, `n % 2**k == n & (2**k - 1)` and `n // 2**k == n >> k`.

## Arithmetic on digit lists
**Asked:** `add_via_digits` and `multiply_via_digits` without changing the inputs; trim leading zeros but keep one digit for zero.

> **Method (addition).** Column by column, pad the shorter list with 0, `carry, digit = divmod(a_i + b_i + carry, b)`; append any final carry. About $d$ steps.

> **Method (multiplication).** Add $a_i b_j$ into position $i + j$ of a result of length $len(a) + len(b)$, carrying as you go. About $d^2$ digit products.

> **Example.** $38 + 47$: `[8,3] + [7,4]`: $8+7 = 15$ (digit 5, carry 1), $3+4+1 = 8$, so `[5,8]` $= 85$. $21 \cdot 14$: `[1,2]`, `[4,1]`: place 0: 4, place 1: $1 + 8 = 9$, place 2: 2, giving 294.

Test by comparing the numeric value of the result with Python's own `+` and `*` over many inputs and bases.

## Loop calculations and a guarded prime test
**Asked:** $2^{90} \bmod 91$, counts of (odd) multiples of 13 up to 1000, $\sum k$ and $\sum k^2$ to 1000; a brute-force `guarded_prime` that refuses inputs above $10^6$.

**Method:** loops/`sum` with generator expressions, checked against closed forms $\frac{n(n+1)}{2}$ and $\frac{n(n+1)(2n+1)}{6}$; for the prime test handle $n < 2$, check the cap first, then try divisors.

> **Example.** $\sum_{k=1}^{100} k = 5050$, $\sum_{k=1}^{100} k^2 = 338350$; multiples of 13 up to 100: $\lfloor 100/13\rfloor = 7$.

## Exponentiation (extension)
**Asked:** `basic_power` ($n$ multiplications), `repeated_squaring(x,k)` $= x^{2^k}$, `fast_power` (binary method), plus a timing comparison.

> **Method (binary exponentiation).** While $n > 0$: if `n & 1`, multiply result by base; square base; `n >>= 1`. Cost $O(\log n)$.

> **Example.** $2^6$, $6 = 110_2$: bit 0 skip (base 4), bit 1 result 4 (base 16), bit 1 result 64.

`n & 1` is bitwise (equals `n % 2`), unlike logical `and`: `6 & 1` is 0, `6 and 1` is 1.

## Further practice
SageMath tasks: keep an exact nested expression exact, build lists (powers, factorials, Pascal rows, Fibonacci in several ways, e.g. via powers of $`\begin{pmatrix}1&1\\1&0\end{pmatrix}`$), construct matrices (multiplication table, identity, Vandermonde). Finish with a short correctness note: condition used, tests run, edge cases, what tests cannot prove, cost.

## Methods
- Exact integer comparison and `%` for divisibility; never floats for exact answers.
- `range`/slicing rules: stop excluded, `len(range(a,b)) = b - a`.
- Digit extraction by repeated `divmod`; rebuilding by Horner.
- Digit counting by division or `bit_length`, not `log`.
- Schoolbook addition ($`O(d)`$) and multiplication ($`O(d^2)`$) with carries.
- Binary exponentiation, $O(\log n)$ multiplications.
- Testing with known values, edge cases, exhaustive small and random large inputs.
