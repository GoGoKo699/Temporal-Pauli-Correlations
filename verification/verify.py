"""Deterministic finite checks for the temporal Pauli test."""

from cmath import exp
from fractions import Fraction
from itertools import product
from math import isclose, pi, prod, sqrt
from random import Random
import sys

I = ((1, 0), (0, 1))
X = ((0, 1), (1, 0))
Y = ((0, -1j), (1j, 0))
Z = ((1, 0), (0, -1))
PAULI = (I, X, Y, Z)
LABELS = range(4)
AXES = range(1, 4)
TOLERANCE = 1e-11


def multiply(left, right):
    return tuple(tuple(sum(x * y for x, y in zip(row, col))
                       for col in zip(*right)) for row in left)


def adjoint(matrix):
    return tuple(tuple(value.conjugate() for value in col)
                 for col in zip(*matrix))


def apply(operator, matrix):
    return multiply(multiply(operator, matrix), adjoint(operator))


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def pairing(left, right):
    return trace(multiply(left, right)).real


def character(axis, label):
    return 1 if axis == 0 or label == 0 or axis == label else -1


def word_character(axes, labels):
    return prod(character(a, x) for a, x in zip(axes, labels))


def check_character_maps():
    for axis, basis in product(LABELS, repeat=2):
        terms = [apply(operator, PAULI[basis]) for operator in PAULI]
        expected = PAULI[axis] if basis == axis else ((0, 0), (0, 0))
        actual = tuple(tuple(sum(character(axis, label) * matrix[i][j]
                                 for label, matrix in enumerate(terms)) / 4
                             for j in range(2)) for i in range(2))
        assert actual == expected, (axis, basis)
        assert abs(pairing(PAULI[axis], PAULI[basis]) / 2) ** 2 == (axis == basis)

    for k in range(1, 4):
        for axes in product(AXES, repeat=k):
            for missing in range(k):
                for kept in product(LABELS, repeat=k - 1):
                    assert sum(word_character(axes, kept[:missing] + (x,) + kept[missing:])
                               for x in LABELS) == 0


def unitary(rng):
    p = rng.random()
    a = sqrt(p) * exp(2j * pi * rng.random())
    b = sqrt(1 - p) * exp(2j * pi * rng.random())
    return ((a, b), (-b.conjugate(), a.conjugate()))


def instrument(rng):
    # K_b = U_b D_b V, with D_0^2 + D_1^2 = I.
    p, q = (rng.uniform(0.05, 0.95) for _ in range(2))
    right = unitary(rng)
    diagonals = [((sqrt(a), 0), (0, sqrt(b))) for a, b in ((p, q), (1-p, 1-q))]
    return tuple(multiply(multiply(unitary(rng), diagonal), right)
                 for diagonal in diagonals)


def check_instrument(operators):
    effects = [multiply(adjoint(operator), operator) for operator in operators]
    for i, j in product(range(2), repeat=2):
        assert abs(sum(effect[i][j] for effect in effects) - I[i][j]) < TOLERANCE
    for operator in operators:
        scale = trace(apply(operator, I)).real
        for a in AXES:
            output = apply(operator, PAULI[a])
            total = sum((pairing(PAULI[b], output) / scale) ** 2 for b in AXES)
            assert total <= 1 + TOLERANCE
            assert abs(trace(output).real) / scale <= 1 + TOLERANCE


def probability(initial, labels, outcomes, tree):
    state = initial
    for j, (label, bit) in enumerate(zip(labels, outcomes)):
        state = apply(PAULI[label], state)
        state = apply(tree[outcomes[:j]][bit], state)
    return trace(state).real


def score(initial, axes, outcomes, tree):
    value = pairing(PAULI[axes[0]], initial)
    for j, (axis, bit) in enumerate(zip(axes, outcomes)):
        operator = tree[outcomes[:j]][bit]
        next_axis = axes[j+1] if j+1 < len(axes) else 0
        value *= (pairing(PAULI[next_axis], apply(operator, PAULI[axis]))
                  / trace(apply(operator, I)).real)
    return value


def check_adaptive_tree():
    rng = Random(28133)
    plus = ((1, 0), (0, 0))
    minus = ((0, 0), (0, 1))
    check_instrument((plus, minus))
    k = 3
    axis_words = tuple(product(AXES, repeat=k))
    label_words = tuple(product(LABELS, repeat=k))
    prefixes = tuple(prefix for t in range(k) for prefix in product(range(2), repeat=t))
    projective = {prefix: (plus, minus) for prefix in prefixes}
    for outcomes in product(range(2), repeat=k):
        assert abs(score(plus, (3,) * k, outcomes, projective)) == 1
        assert all(score(plus, word, outcomes, projective) == 0
                   for word in axis_words if word != (3,) * k)

    for _ in range(8):
        tree = {prefix: instrument(rng) for prefix in prefixes}
        for operators in tree.values():
            check_instrument(operators)
        state = apply(unitary(rng), plus)
        alternative = {word: apply(unitary(rng), plus) for word in axis_words}
        null_mass = 0.0
        average = dict.fromkeys(axis_words, 0.0)
        for outcomes in product(range(2), repeat=k):
            weights = [probability(state, x, outcomes, tree) for x in label_words]
            normalizer = sum(weights)
            null = normalizer / len(weights)
            null_mass += null
            common_budget = varying_budget = 0.0
            for axes in axis_words:
                direct = sum(prob * word_character(axes, x)
                             for prob, x in zip(weights, label_words)) / normalizer
                factorized = score(state, axes, outcomes, tree)
                assert isclose(direct, factorized, abs_tol=TOLERANCE)
                average[axes] += null * factorized
                common_budget += factorized ** 2
                varying_budget += score(alternative[axes], axes, outcomes, tree) ** 2
            assert common_budget <= 1 + TOLERANCE
            assert varying_budget <= 3 + TOLERANCE
        assert isclose(null_mass, 1, abs_tol=TOLERANCE)
        assert all(abs(value) <= TOLERANCE for value in average.values())


def check_mixture():
    epsilon = Fraction(1, 3)
    for k, blocks in ((1, 1), (1, 3), (2, 2)):
        words = tuple(product(LABELS, repeat=k))
        axes = tuple(product(AXES, repeat=k))
        likelihood = {word: [1 + epsilon * word_character(s, word) for s in axes]
                      for word in words}
        chi_squared = Fraction(0)
        for sample in product(words, repeat=blocks):
            ratios = zip(*(likelihood[word] for word in sample))
            mixture = sum(prod(values) for values in ratios) / len(axes)
            chi_squared += (mixture - 1) ** 2
        chi_squared /= len(words) ** blocks
        assert chi_squared == ((1 + epsilon ** 2) ** blocks - 1) / len(axes)


def check_noisy_local():
    for eta, t in product((0.0, 0.3, 1 / sqrt(3), 0.8, 1.0),
                          (0.0, 0.1, 0.6, 0.9, 1.0)):
        eigenvalues = [(1 + eta*t) / 4, (1 - eta*t) / 4] * 2
        transverse = eta * sqrt(1 - t*t) / 2
        rx = tuple(tuple(transverse * item for item in row) for row in X)
        ry = tuple(tuple(-transverse * item for item in row) for row in Y)
        rz = (((t + eta) / 2, 0), (0, (t - eta) / 2))
        fisher = 0.0
        for signal, reference in zip((X, Y, Z), (rx, ry, rz)):
            for i, j in product(range(4), repeat=2):
                delta = signal[i // 2][j // 2] * reference[i % 2][j % 2] / 2
                denominator = eigenvalues[i] + eigenvalues[j]
                if denominator:
                    fisher += 2 * abs(delta) ** 2 / denominator
                else:
                    assert delta == 0
        extra = eta**2 * (1 - t*t)**2 / (1 - eta**2*t*t) if eta*t < 1 else 0
        expected = 2 * eta**2 * (1 - t*t) + t*t + extra
        assert isclose(fisher, expected, abs_tol=TOLERANCE)
        assert fisher <= max(1, 3 * eta**2) + TOLERANCE


def check_parallel_cover():
    for k in range(1, 5):
        stabilizers = []
        for word in product((1, 2), repeat=k):
            ys = word.count(2)
            overlap = ((1j) ** ys + (-1j) ** ys) / 2
            if abs(overlap) == 1:
                stabilizers.append(word)
        assert len(stabilizers) == 2 ** (k - 1)
        covered = dict.fromkeys(product(AXES, repeat=k), 0)
        for shift in product(range(3), repeat=k):
            for word in stabilizers:
                image = tuple((a - 1 + d) % 3 + 1 for a, d in zip(word, shift))
                covered[image] += 1
        assert all(count == 2 ** (k - 1) for count in covered.values())


def main():
    if not __debug__:
        sys.exit("Run without Python optimization so verification assertions execute.")
    checks = (
        (check_character_maps, "Pauli Fourier maps, Bell labels and strict marginals"),
        (check_adaptive_tree, "Adaptive transcript probabilities and transfer budgets"),
        (check_mixture, "Exact full-data chi-square mixture"),
        (check_noisy_local, "Reset-local depolarizing SLD values"),
        (check_parallel_cover, "GHZ full-weight coverage"),
    )
    for check, label in checks:
        check()
        print(label + " passed")


if __name__ == "__main__":
    main()
