"""Week 6: prime generation and primality testing.

Solutions from the class notebook, collected in one file.
These are learning exercises, not production cryptography.

Run the file to run the tests:  python 06-prime-generation-and-primality-testing-my-functions.py
"""
from math import gcd, isqrt
import random


def odd_candidate(bits, rng):
    """Random odd number with exactly `bits` bits."""
    if bits < 2:
        raise ValueError("bits must be at least 2")
    n = rng.getrandbits(bits)
    n |= 1 << (bits - 1)
    n |= 1
    return n


def is_prime_trial(n):
    """Exact test by trial division, only for small numbers."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, isqrt(n) + 1):
        if i % 2 != 0:
            if n % i == 0:
                return False
    return True


def primes_up_to(limit):
    """Sieve of Eratosthenes."""
    if limit <= 1:
        return []
    primes = [True] * (limit + 1)
    primes[0] = False
    primes[1] = False
    for i in range(2, isqrt(limit) + 1):
        if primes[i]:
            for j in range(i * i, limit + 1, i):
                primes[j] = False
    return [x for x, flag in enumerate(primes) if flag]


SMALL_PRIMES = primes_up_to(100)


def has_small_factor(n):
    """True if a prime below 100 divides n and n is not that prime itself."""
    return any(n % p == 0 and n != p for p in SMALL_PRIMES)


def fermat_round(n, a):
    """One Fermat round with base a. False proves that n is composite."""
    if n <= 1:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False
    if a < 2 or a > (n - 2):
        raise ValueError("base must be in 2..n-2")
    if gcd(n, a) > 1:
        return False
    return pow(a, n - 1, n) == 1


def fermat_probable_prime(n, rounds, rng):
    """Repeated Fermat test. Carmichael numbers can still pass."""
    if rounds < 1:
        raise ValueError("at least one round is needed")
    if n < 2:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False
    for _ in range(rounds):
        a = rng.randint(2, n - 2)
        if not fermat_round(n, a):
            return False
    return True


def fermat_pseudoprimes(base, limit):
    """Composite numbers up to limit that pass the Fermat test with this base."""
    if base < 2:
        return []
    pseudoprimes = []
    for i in range(base + 2, limit + 1):  # starts where the base is allowed
        if is_prime_trial(i):
            continue
        if gcd(base, i) != 1:
            continue
        if fermat_round(i, base):
            pseudoprimes.append(i)
    return pseudoprimes


def is_composite(n):
    if n < 4:
        return False
    if n % 2 == 0 or n % 3 == 0:
        return True
    for i in range(5, isqrt(n) + 1):
        if n % i == 0 or n % (i + 2) == 0:
            return True
    return False


def prime_factors(n):
    """Different prime factors of n (added later, the notebook had a ready function for this)."""
    found, p = [], 2
    while p * p <= n:
        if n % p == 0:
            found.append(p)
            while n % p == 0:
                n //= p
        p += 1
    return found + [n] if n > 1 else found


def is_carmichael(n):
    """Korselt: no repeated prime factor, and p - 1 divides n - 1 for every prime factor p."""
    if not is_composite(n):
        return False
    f = prime_factors(n)
    x = 1
    for p in f:
        x *= p
    if x != n:
        return False
    for p in f:
        if (n - 1) % (p - 1) != 0:
            return False
    return True


def carmichael_numbers(limit):
    return [x for x in range(561, limit + 1) if is_carmichael(x)]


def decompose_twos(value):
    """(s, d) with value == 2**s * d and d odd."""
    if value <= 0 or value % 2 != 0:
        raise ValueError("value must be positive and even")
    s = (value & -value).bit_length() - 1
    d = value >> s
    return s, d


def miller_rabin_round(n, a):
    """One Miller-Rabin round with base a. False proves that n is composite."""
    if n < 2:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False
    if a < 2 or a > (n - 2):
        raise ValueError("base must be in 2..n-2")
    s, d = decompose_twos(n - 1)
    x = pow(a, d, n)
    if x == 1 or x == (n - 1):
        return True
    for _ in range(s - 1):
        x = (x * x) % n
        if x == 1:
            return False
        if x == (n - 1):
            return True
    return False


def miller_rabin(n, rounds=10, rng=None):
    """Probable-prime test with `rounds` different random bases."""
    if rounds < 1:
        raise ValueError("at least one round is needed")
    if n < 2:
        return False
    for i in SMALL_PRIMES:
        if n == i:
            return True
        if n % i == 0:
            return False
    rng = rng or random.SystemRandom()
    bases = set()
    while len(bases) < min(rounds, n - 3):
        x = rng.randint(2, n - 2)
        if x in bases:
            continue
        bases.add(x)
        if not miller_rabin_round(n, x):
            return False
    return True


def strong_pseudoprimes(base, limit):
    """Composite numbers up to limit that pass one Miller-Rabin round with this base."""
    if base < 2:
        return []
    pseudoprimes = []
    for i in range(max(5, base + 2), limit + 1):
        if is_composite(i) and miller_rabin_round(i, base):
            pseudoprimes.append(i)
    return pseudoprimes


def generate_probable_prime(bits, rounds=20, rng=None, max_attempts=100_000):
    """(prime, attempts) with exactly `bits` bits, or (None, max_attempts)."""
    if bits < 2:
        raise ValueError("bits must be at least 2")
    rng = rng or random.SystemRandom()
    if bits == 2:
        return rng.choice([2, 3]), 1
    for i in range(1, max_attempts + 1):
        candidate = odd_candidate(bits, rng)
        if has_small_factor(candidate):
            continue
        if miller_rabin(candidate, rounds, rng):
            return candidate, i
    return None, max_attempts


def generate_safe_prime(bits, rounds=20, rng=None, max_outer=100_000):
    """(p, q, attempts) with p = 2q + 1, both prime, or (None, None, max_outer)."""
    if bits < 3:
        raise ValueError("bits must be at least 3")
    rng = rng or random.SystemRandom()
    for i in range(1, max_outer + 1):
        q, _ = generate_probable_prime(bits - 1, rounds, rng)
        if q is None:
            continue
        p = 2 * q + 1
        if has_small_factor(p):
            continue
        if miller_rabin(p, rounds, rng):
            return p, q, i
    return None, None, max_outer


def expect_error(function, *args):
    try:
        function(*args)
    except ValueError:
        return
    raise AssertionError(f"{function.__name__}{args} should raise ValueError")


def run_tests():
    rng = random.Random(1)
    for bits in range(2, 40):
        n = odd_candidate(bits, rng)
        assert n.bit_length() == bits and n % 2 == 1
    assert primes_up_to(30) == [n for n in range(31) if is_prime_trial(n)] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

    assert fermat_probable_prime(7, 1, rng) is True
    assert fermat_probable_prime(1, 5, rng) is False
    assert fermat_pseudoprimes(2, 1200) == [341, 561, 645, 1105]
    assert carmichael_numbers(3000) == [561, 1105, 1729, 2465, 2821]
    assert all(value == 2 ** s * d and d % 2 for value in range(2, 500, 2) for s, d in [decompose_twos(value)])
    assert strong_pseudoprimes(2, 5000) == [2047, 3277, 4033, 4681]

    assert all(miller_rabin(n, 12, rng) == is_prime_trial(n) for n in range(20_000))
    assert miller_rabin(1009 * 1013, 5, rng) is False
    assert miller_rabin(101, 500, rng) is True

    for bits in (2, 3, 8, 16, 32):
        p, attempts = generate_probable_prime(bits, 20, rng)
        assert isinstance(p, int) and p.bit_length() == bits and is_prime_trial(p) and attempts >= 1
    for bits in (3, 8, 16):
        p, q, _ = generate_safe_prime(bits, 20, rng)
        assert p == 2 * q + 1 and p.bit_length() == bits and is_prime_trial(p) and is_prime_trial(q)
    assert generate_probable_prime(24, 5, random.Random(7)) == generate_probable_prime(24, 5, random.Random(7))

    for bad in ((odd_candidate, 1, rng), (fermat_round, 15, 1), (fermat_probable_prime, 13, 0, rng), (miller_rabin_round, 15, 14),
                (miller_rabin, 1009 * 1013, 0, rng), (decompose_twos, 7), (generate_probable_prime, 1), (generate_safe_prime, 2)):
        expect_error(*bad)
    print("all tests passed")


if __name__ == "__main__":
    run_tests()
