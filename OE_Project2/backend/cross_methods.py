import random
import numpy as np


def single_point_crossover(p1, p2):

    point = random.randint(1, len(p1)-1)

    c1 = np.concatenate((p1[:point], p2[point:]))
    c2 = np.concatenate((p2[:point], p1[point:]))

    return c1, c2


def two_point_crossover(p1, p2):

    p1i = random.randint(1, len(p1)-2)
    p2i = random.randint(p1i+1, len(p1)-1)

    c1 = np.concatenate((p1[:p1i], p2[p1i:p2i], p1[p2i:]))
    c2 = np.concatenate((p2[:p1i], p1[p1i:p2i], p2[p2i:]))

    return c1, c2


def uniform_crossover(p1, p2):

    c1 = []
    c2 = []

    for b1, b2 in zip(p1, p2):

        if random.random() < 0.5:
            c1.append(b1)
            c2.append(b2)
        else:
            c1.append(b2)
            c2.append(b1)

    return np.array(c1), np.array(c2)


def grain_crossover(p1, p2, grain=3):

    child = p1.copy()

    for i in range(0, len(p1), grain):

        if random.random() < 0.5:
            child[i:i+grain] = p2[i:i+grain]

    return child, child.copy()



def arithmetic_crossover(p1, p2, alpha=0.5):
    c1 = alpha * p1 + (1 - alpha) * p2
    c2 = alpha * p2 + (1 - alpha) * p1
    return c1, c2


def linear_crossover(p1, p2):
    c1 = 0.5 * (p1 + p2)
    c2 = 1.5 * p1 - 0.5 * p2
    return c1, c2


def blx_alpha(p1, p2, alpha=0.5):
    c1, c2 = [], []

    for x, y in zip(p1, p2):
        d = abs(x - y)
        low = min(x, y) - alpha * d
        high = max(x, y) + alpha * d

        c1.append(np.random.uniform(low, high))
        c2.append(np.random.uniform(low, high))

    return np.array(c1), np.array(c2)


def alpha_beta_crossover(p1, p2, alpha=0.5, beta=0.3):
    c1 = alpha * p1 + beta * p2
    c2 = beta * p1 + alpha * p2
    return c1, c2


def average_crossover(p1, p2):
    child = (p1 + p2) / 2
    return child, child.copy()