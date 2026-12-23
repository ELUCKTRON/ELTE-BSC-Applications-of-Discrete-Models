# 11 - Polynomial Arithmetic and CRC

> Summary of exercise sheet 11 of Applications of Discrete Models. Not official material.

This class builds a small polynomial toolkit on coefficient lists (arithmetic, division, Horner, gcd, derivatives, multiplicity) and then uses polynomials over $`\mathbb{F}_2`$ for cyclic redundancy checks (CRC). Results are compared with SageMath (`quo_rem`, `gcd`, polynomial rings over `GF(2)`).

## Representation
$a_0 + a_1x + \dots + a_nx^n$ is stored lowest degree first as $[a_0, \dots, a_n]$ with zeros for missing terms and trailing zeros trimmed; the zero polynomial gets degree $-1$. Example: $2x^3 - 3x^2 + 5 \to [5, 0, -3, 2]$.

> **Warning.** Over $`\mathbb{Z}_m`$ with $m$ composite, degrees can drop and division can fail: in $`\mathbb{Z}_6`$, $(2x+1)(3x+2) = 6x^2 + 7x + 2 = x + 2$. Also a polynomial is not its function: over $`\mathbb{F}_2`$, $x^2 + x \ne 0$ yet it is 0 at both points.

## Polynomial class and arithmetic
**Asked:** complete a `Polynomial` class with `degree`, `+`, `*` and `divmod`.

> **Method.** Add position by position. Multiply by convolution: $`(pq)_k = \sum_{i+j=k} p_i q_j`$. Divide (over a field) by repeatedly cancelling the leading term: $q$ gets $\frac{\text{lead}(r)}{\text{lead}(b)}x^{\deg r - \deg b}$, $r$ loses that multiple of $b$, until $\deg r < \deg b$.

> **Example.** $(x^3 - 2x + 5) \div (x^2 + x)$: first $x$, leaving $-x^2 - 2x + 5$; then $-1$, leaving $-x + 5$. So $q = x - 1$, $r = -x + 5$.

## Horner and synthetic division
**Asked:** `horner(coefficients, c, modulus)`, `synthetic_division(coefficients, c)` by $x - c$, and `value_and_derivative` giving $p(c)$ and $p'(c)$ in one pass.

> **Method (Horner).** $b \leftarrow a_n$; for $a_{n-1}, \dots, a_0$: $b \leftarrow bc + a$. The intermediate $b$'s are the quotient by $x - c$, the last one is the remainder $p(c)$.

> **Example.** $2x^3 - 3x^2 + 5$ at $c = 2$: $2 \to 1 \to 2 \to 9$. So $p(2) = 9$ and $p = (x - 2)(2x^2 + x + 2) + 9$.

> **Method (extended Horner).** Also keep $d$, starting at 0, and update $d \leftarrow dc + b$ *before* $b \leftarrow bc + a$; at the end $b = p(c)$, $d = p'(c)$.

## Roots, derivatives, multiplicity, gcd
**Asked:** `formal_derivative_coefficients`, `root_multiplicity(p, r)` (how often $x - r$ divides $p$), `polynomial_gcd` and `polynomial_xgcd` ($s a + t b = \gcd$, made monic).

> **Rule.** A root of multiplicity $k$ is a root of $p'$ with multiplicity $k-1$; so $c$ is a repeated root iff $p(c) = p'(c) = 0$. $\gcd(p, p')$ collects the repeated factors, and $p / \gcd(p,p')$ has each root once.

> **Example.** $p = (x-1)^2(x+2) = x^3 - 3x + 2$, $p' = 3x^2 - 3$. At 1: both vanish (double root); at $-2$: $p = 0$, $p' = 9$ (simple). $\gcd(p,p') = x - 1$.

Polynomial Euclid is the integer loop unchanged: `a, b = b, a % b`, then divide by the leading coefficient.

## Further practice (algebra)
- **Families:** for $n > 0$ build $\sum_k kx^k$, $\sum_k x^{2k}$, $\prod_{j=1}^n (x - j)$, $(x-2)^n$, and $\prod_j (x-j)^j$.
- **Finite ring inspection:** using only `+`, `*`, `==` decide commutativity, find zero, identity and a zero divisor, test for an integral domain (e.g. $`\mathbb{Z}_n`$, $2\times2$ matrices).
- **Multiple-root parameter:** search integer $a$ and roots in $[-20, 20]$ with $p(r) = p'(r) = 0$ for $x^5 - ax^2 - ax + 1$.
- **Divisibility over $`\mathbb{F}_{19}`$:** try every $c$ and keep those where $x^2 + cx + c^2$ leaves remainder 0 on a given quintic.

## Bits as polynomials over $`\mathbb{F}_2`$
A bit string read high degree first is a 0/1 polynomial: $1011 = x^3 + x + 1$. Addition and subtraction are both XOR, so long division is: whenever the leading bit is 1, XOR the generator underneath.

**Asked:** `crc_remainder(dividend, generator)`, `crc_encode(message, generator)`, `crc_check(codeword, generator)`, a random-message experiment and systematic error tests.

> **Method (CRC).** For a generator $g$ of degree $r$: append $r$ zeros to the message, divide by $g$ mod 2, and append the $r$-bit remainder. The codeword is a multiple of $g$; the receiver accepts iff its remainder is 0.

> **Example.** $g = 1011$, message $1101$: divide $1101000$; after four XOR steps the remainder is $001$. Codeword $1101001$, which leaves remainder $000$.

> **Rule (detection).** A received word is $t + e$; the error is missed exactly when $g \mid e$. With a good $g$, all single-bit errors and short bursts (span $\le \deg g$) are caught; adding a shifted copy of $g$ never is.

> **Example.** Flipping bit 2 gives $1111001$, remainder $110$: detected. Adding $x^3 g$ gives $0110001$, remainder $000$: undetected.

> **Warning.** A CRC detects accidents only. Anyone can change the message and recompute the CRC; authenticity needs a MAC or a digital signature.

## Methods
- Constant-first coefficient lists; degree $-1$ for zero.
- Addition by position, multiplication by convolution, division by leading-term cancellation (over a field).
- Horner for $p(c)$; synthetic division for the quotient by $x - c$; extended Horner for $p'(c)$.
- Repeated root iff $p(c) = p'(c) = 0$; polynomial Euclid and extended Euclid.
- Mod-2 long division with XOR; CRC encode by appending the remainder, check by remainder 0.
- Error $e$ undetected iff $g \mid e$.
