# 09 - Diffie-Hellman Key Agreement

> Summary of exercise sheet 09 of Applications of Discrete Models. Not official material.

This class covers the theory (key agreement vs encryption, orders, two worked exchanges, DLP/CDH, validation) and builds a complete teaching Diffie-Hellman over a safe-prime subgroup, with validation at every step. Running example: the safe prime $p = 47 = 2\cdot23 + 1$.

## Key agreement, not encryption
**Asked:** explain the difference and what textbook Diffie-Hellman outputs.

Encryption turns a message into ciphertext. Diffie-Hellman produces no ciphertext; it leaves both parties with the same number $Z = g^{ab} \bmod p$. Call $Z$ the *shared value*: a real system feeds it into a key-derivation function and then encrypts with a symmetric cipher.

## Order and generated subgroup
**Asked:** `multiplicative_order(g, p)` (multiply until 1; reject non-prime $p$ and $g \equiv 0$) and `generated_subgroup(g, p)` $= [g^0, \dots, g^{r-1}]$.

> **Method.** $x = g$, $r = 1$; while $x \ne 1$: $x \leftarrow xg \bmod p$, $r \leftarrow r + 1$. The subgroup has exactly $r$ elements.

## Primitive roots for a safe prime
**Asked:** `is_primitive_root_safe_prime(g0, p, q)` and `find_primitive_root_safe_prime(p, q)`; explain why two tests suffice.

> **Rule.** For $p = 2q + 1$ the possible orders are $1, 2, q, 2q$. So $g_0$ (with $2 \le g_0 \le p-2$) is primitive iff $g_0^2 \ne 1$ and $g_0^q \ne 1$.

> **Example.** $p = 47$: $2^{23} \equiv 1$, so 2 has order 23 (not primitive). $5^2 = 25 \ne 1$ and $5^{23} \equiv 46 \ne 1$, so 5 is a primitive root.

## Parameters and their validation
**Asked:** `dh_public_parameters(bits, rng)`: safe prime, primitive root $g_0$, then $g = g_0^2$; `validate_domain_parameters(p, q, g)` returning `True`/`False` without raising.

> **Method (validation).** Accept $(p, q, g)$ iff $p = 2q + 1$, both prime, $2 \le g \le p - 2$, and $g^q \equiv 1 \pmod p$ (then $g$ has order exactly $q$, since $q$ is prime and $g \ne 1$).

> **Example.** $g = 5^2 = 25$: $(47, 23, 25)$ is valid. $(47, 23, 5)$ fails ($5^{23} \equiv 46$); $(45, 22, \cdot)$ fails (not prime); $(47, 23, 46)$ fails the range.

## Key pairs and peer validation
**Asked:** `dh_keypair(p, q, g, rng)` (validate parameters, private $x$ uniform in $1..q-1$, public $g^x$); `validate_public_value(p, q, Y)`; `dh_shared_key(p, q, own_private, other_public)` that checks before exponentiating.

> **Rule (peer value).** Accept $Y$ only if $2 \le Y \le p - 2$ and $Y^q \equiv 1 \pmod p$; otherwise raise an error.

The range test removes 1 and $-1$ (which would force a guessable $Z$); the power test keeps $Y$ inside the order-$`q`$ subgroup. Private values are drawn at random (`secrets` in real code); public values are computed from them.

> **Example.** For $p = 47$, $q = 23$: $Y = 1$ rejected (range), $Y = 2$ accepted ($2^{23} \equiv 1$), $Y = 5$ rejected ($5^{23} \equiv 46$), $Y = 46$ rejected ($= -1$).

## The exchange
**Asked:** `simulate_dh(p, q, g, rng)` reusing the functions above, and `simulate_textbook_dh(p, g, a, b)` with a primitive root and exponents in $1..p-2$; also the two hand examples mod 23 ($Z = 19$ in the full group, $Z = 16$ in the subgroup).

> **Method.** Alice: $A = g^a$; Bob: $B = g^b$. Alice computes $B^a$, Bob $A^b$; both are $g^{ab}$ because $(g^b)^a = g^{ba} = g^{ab} = (g^a)^b$.

> **Example.** $p = 47$, $g = 25$, $a = 3$, $b = 7$: $A = 25^3 \equiv 21$, $B = 25^7 \equiv 27$. Both pass validation, and $27^3 \equiv 21^7 \equiv 37$, so $Z = 37$.

## What an observer can do
**Asked:** define DLP and CDH; list what a passive observer sees; explain why solving DLP breaks the exchange.

> **Definition.** DLP: from $g, p, A = g^a$ find $a$. CDH: from $g^a, g^b$ find $g^{ab}$.

The observer sees $p, q, g, A, B$ and wants $Z$. Solving the DLP gives $a$ and then $Z = B^a$; the direct assumption is that CDH is hard. For $q = 23$ a brute-force loop over $x = 1..q-1$ finds $a$ instantly; with standard 2048-bit groups it is infeasible.

> **Example.** Observer sees $A = 21$: tries $25^1, 25^2, 25^3 \equiv 21$, so $a = 3$, and $27^3 \equiv 37$ reveals $Z$.

## Further practice
- List all primitive roots mod 23 and all generators of the order-11 subgroup; squaring each primitive root lands on a subgroup generator (several roots give the same one).
- For every pair of private exponents in the teaching subgroup, check public-value validity and equality of both shared values (100 pairs).
- Confirm that invalid parameters, out-of-range private exponents and peer values 1 or $-1$ raise errors.
- Verify orders and the shared value with SageMath's `GF(p)`.

## Methods
- Order by repeated multiplication; subgroup as one full cycle of powers.
- Safe-prime primitive root test: $g_0^2 \ne 1$ and $g_0^q \ne 1$.
- Subgroup generator $g = g_0^2$ of order $q$.
- Parameter check: safe prime, $2 \le g \le p-2$, $g^q = 1$.
- Peer check before use: $2 \le Y \le p-2$, $Y^q = 1$.
- Shared value $Z = (\text{peer})^{\text{own}} \bmod p$; brute-force DLP only works for toy sizes.
