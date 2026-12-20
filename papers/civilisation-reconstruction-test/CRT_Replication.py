"""Reproduce the finite model in The Civilisation Reconstruction Test.

Python 3.9+; standard library only. Run with: python3 CRT_Replication.py
All units are abstract. No agents, external data, networks or stochastic samples.
"""
from fractions import Fraction
from itertools import product
from math import comb

TARGET = Fraction(19, 20)
# Values are the number of periods before a kit can meet demand.
POLICIES = {"stock": None, "immediate": 3, "delayed": 5}

def histories(horizon, block):
    """All equiprobable bit histories; repeat each bit 'block' times."""
    assert horizon % block == 0
    for bits in product((0, 1), repeat=horizon // block):
        yield tuple(bit for bit in bits for _ in range(block))

def evaluate(history, stock, policy):
    """Return ordinary service and joint service-with-renewal indicators."""
    lag = POLICIES[policy]
    for i, demand in enumerate(history):
        if lag is None or i < lag:
            stock -= demand
            if stock < 0:
                return False, False
    # Remove all inherited spares. Two further periods each require one
    # newly made unit. A commissioned kit succeeds deterministically.
    return True, lag is not None and lag <= len(history)

def table(horizon, block):
    """Count how many spares are needed on each history, then cumulate."""
    for policy, lag in POLICIES.items():
        n = horizon if lag is None else lag
        freq = [0] * (n + 1)
        for h in histories(horizon, block):
            need = sum(h[:n])
            freq[need] += 1
            assert evaluate(h, need, policy) == (True, lag is not None)
            if need:
                assert evaluate(h, need - 1, policy) == (False, False)
        counts = [Fraction(sum(freq[:k+1]), sum(freq)) for k in range(n + 1)]
        if block == 1:
            assert freq == [comb(n, k) * 2 ** (horizon - n) for k in range(n + 1)]
        minimum = next(k for k, p in enumerate(counts) if p >= TARGET)
        print(horizon, block, policy, 'spares', minimum, 'cost',
              minimum + 4 * (lag is not None), 'P(service)', counts[minimum],
              'P(joint)', counts[minimum] if lag is not None else 0,
              'P(service with one fewer spare)', counts[minimum - 1])

if __name__ == "__main__":
    for horizon, block in ((8, 1), (16, 1), (8, 2)):
        table(horizon, block)
    for cells in (1, 12):
        n = 1
        while Fraction(19, 20) ** n > Fraction(1, 20 * cells):
            n += 1
        print('Minimum all-success trials per cell:', n, 'for', cells, 'cells')
