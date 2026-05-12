import numpy as np


def rastrigin(x):

    N = len(x)

    return 10*N + sum((xi**2 - 10*np.cos(2*np.pi*xi)) for xi in x)


def fitness(x):

    return 1 / (1 + rastrigin(x))