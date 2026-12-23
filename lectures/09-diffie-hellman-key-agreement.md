# 09 - Diffie-Hellman Key Agreement

> Summary of lecture 09 of Applications of Discrete Models. Not official material.

## The goal
Two parties want a common secret key for fast symmetric encryption, but every message between them can be read (and maybe changed) by an observer. Diffie-Hellman lets both *compute* the same secret without ever sending it. It is key agreement, not encryption: a full application still has to validate inputs, derive actual keys from the shared value, and authenticate the participants.

Ingredients from earlier weeks: arithmetic mod a prime, fast modular exponentiation, safe primes, orders and cyclic groups, the hardness of discrete logs, and strong random exponents.

## Groups, orders and generators
For a prime $p$, the nonzero residues $`\mathbb{Z}_p^* = \{1,\dots,p-1\}`$ form a multiplicative group of size $p - 1$.

> **Definition.** The order of $g$ is the least $r > 0$ with $g^r \equiv 1 \pmod p$; $`\langle g\rangle = \{1, g, \dots, g^{r-1}\}`$ is the cyclic subgroup it generates. A primitive root has order $p - 1$.

Example: 5 is a primitive root modulo 23, since its order there is the full 22.

## Safe primes and the order-$`q`$ subgroup
If $p = 2q + 1$ with $p, q$ prime, then $`|\mathbb{Z}_p^*| = 2q`$ and every element order is one of $1, 2, q, 2q$.

> **Rule (primitive root for a safe prime).** $g_0$ has order $2q$ iff $g_0^2 \not\equiv 1$ and $g_0^q \not\equiv 1 \pmod p$.

> **Rule (subgroup generator).** $g$ has order exactly $q$ iff $g \ne 1$ and $g^q \equiv 1 \pmod p$ (because $q$ is prime).

> **Property.** If $g_0$ is a primitive root of a safe prime, then $g = g_0^2 \bmod p$ has order $q$.

Why: $g^q = g_0^{2q} \equiv 1$, so the order divides the prime $q$; and $g \ne 1$, otherwise $g_0$ would have order at most 2.

> **Example.** $p = 23$, $q = 11$, $g_0 = 5$: $g = 25 \bmod 23 = 2$, and $2^{11} = 2048 \equiv 1 \pmod{23}$, so 2 has order 11.

## The exchange
Public parameters $(p, q, g)$: safe prime $p = 2q + 1$, $g$ of order $q$.

1. Alice picks a secret $`a \in \{1,\dots,q-1\}`$ uniformly at random and publishes $A = g^a \bmod p$.
2. Bob independently picks $b$ and publishes $B = g^b \bmod p$.
3. Alice computes $Z_A = B^a \bmod p$; Bob computes $Z_B = A^b \bmod p$.

> **Theorem (correctness).** With honest parameters and messages, $Z_A = (g^b)^a = g^{ab} = (g^a)^b = Z_B$.

Note that the final step uses one's own secret and the *other side's public value*; $g$ itself is not used again.

> **Example (full group).** $p = 23$, $g_0 = 5$, $a = 7$, $b = 21$: $A = 17$, $B = 14$, and $14^7 \equiv 17^{21} \equiv 19 \pmod{23}$.

> **Example (subgroup).** $p = 23$, $q = 11$, $g = 2$, $a = 6$, $b = 8$: $A = 64 \bmod 23 = 18$, $B = 256 \bmod 23 = 3$, shared $3^6 \equiv 18^8 \equiv 16$.

Toy numbers like these can be broken by trying every exponent; they only illustrate the arithmetic.

## Why an observer is stuck
Computing $a \mapsto g^a \bmod p$ is fast (cost proportional to the bit length of $a$); going back is a different matter.

> **Definition (DLP).** Given $p$, $g$ and $A = g^a \bmod p$, find $a$.

> **Definition (CDH).** Given $g^a$ and $g^b \bmod p$ (but not $a, b$), find $g^{ab} \bmod p$.

A passive observer sees $p, q, g, A, B$. An efficient DLP solver gives $a$ and then $Z = B^a$, so DLP hardness is necessary. The security of the shared value itself is usually stated as CDH being hard in the chosen group; the two problems are related but not the same thing.

## Validating the peer's public value
Never raise an arbitrary received number to your secret exponent.

> **Rule (public value check).** For the order-$`q`$ subgroup, accept $Y$ only if $2 \le Y \le p - 2$ and $Y^q \equiv 1 \pmod p$.

The range check removes $1$ and $p - 1 \equiv -1$; the power check confirms membership in the intended subgroup. An honest $Y = g^x$ always passes, since $(g^x)^q = (g^q)^x = 1$.

| $Y$ | $Y^{11} \bmod 23$ | verdict |
|---|---|---|
| 1 | 1 | reject (identity) |
| 2 | 1 | accept |
| 4 | 1 | accept |
| 5 | 22 | reject (not in subgroup) |
| 22 | 22 | reject ($-1$) |

This blocks forced trivial secrets and small-subgroup tricks; real systems follow the exact checks of their standard.

> **Warning.** The plain exchange authenticates nobody. An active attacker in the middle can run one exchange with each side and read everything; a secure protocol must add authentication and a key-derivation step on top of $g^{ab}$.

## In one minute
- Diffie-Hellman produces a shared value $g^{ab} \bmod p$ without sending it; it does not encrypt.
- Use a safe prime $p = 2q+1$ and a generator $g$ of the order-$`q`$ subgroup ($g = g_0^2$ works).
- Order test for safe primes: $g_0^2 \ne 1$ and $g_0^q \ne 1$ means order $2q$.
- Each side: random secret exponent, publish $g^x$, raise the peer's value to its own secret.
- Security rests on DLP / CDH being hard in a large, well-chosen group.
- Check each received $Y$: $2 \le Y \le p-2$ and $Y^q \equiv 1$.
- Unauthenticated DH is open to man-in-the-middle attacks.
