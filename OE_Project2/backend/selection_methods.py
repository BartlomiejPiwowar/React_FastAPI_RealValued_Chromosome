import random


def best_selection(population):

    population.sort(key=lambda x: x.fitness, reverse=True)

    return population[0]


def roulette_selection(population):

    total = sum(ind.fitness for ind in population)

    pick = random.uniform(0, total)

    current = 0

    for ind in population:

        current += ind.fitness

        if current > pick:
            return ind


def tournament_selection(population, k=3):

    sample = random.sample(population, k)

    sample.sort(key=lambda x: x.fitness, reverse=True)

    return sample[0]