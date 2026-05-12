import random

from configuration import Configuration
from population import Population
from individual import Individual

from selection_methods import *

from cross_methods import *
from mutation import *


class GeneticAlgorithm:

    def __init__(self):
        self.population = Population()
        self.population.evaluate()

    def select(self):
        pop = self.population.individuals

        if Configuration.selection_method == "roulette":
            return roulette_selection(pop)

        if Configuration.selection_method == "tournament":
            return tournament_selection(pop)

        return best_selection(pop)

    def crossover(self, p1, p2):

        c1 = p1.chromosome.values.copy()
        c2 = p2.chromosome.values.copy()

        if random.random() > Configuration.crossover_probability:
            return c1, c2

        method = Configuration.crossover_method

        if method == "linear":
            return linear_crossover(c1, c2)

        if method == "blx_alpha":
            return blx_alpha(c1, c2)

        if method == "alpha_beta":
            return alpha_beta_crossover(c1, c2)

        if method == "average":
            return average_crossover(c1, c2)

        return arithmetic_crossover(c1, c2)

    def mutate(self, chromosome):

        if Configuration.mutation_method == "gaussian":
            gaussian_mutation(chromosome, Configuration.mutation_probability)
        else:
            uniform_mutation(chromosome, Configuration.mutation_probability)

    def run(self):

        best_history = []
        best_positions = []
        population_positions = []

        for epoch in range(Configuration.epochs):

            new_population = []

            elites = []
            if Configuration.elitism_enabled:
                elites = [self.population.best()]

            while len(new_population) < Configuration.population_size:

                p1 = self.select()
                p2 = self.select()

                c1, c2 = self.crossover(p1, p2)

                self.mutate(c1)
                self.mutate(c2)

                child1 = Individual()
                child2 = Individual()

                child1.chromosome.values = c1
                child2.chromosome.values = c2

                child1.evaluate()
                child2.evaluate()

                new_population.append(child1)
                new_population.append(child2)

            if Configuration.elitism_enabled and elites:
                new_population[:len(elites)] = elites

            self.population.individuals = new_population[:Configuration.population_size]

            best = self.population.best()

            best_history.append(best.fitness)
            best_positions.append(best.chromosome.values.tolist())
            population_positions.append([
                ind.chromosome.values.tolist()
                for ind in self.population.individuals
            ])

        best = self.population.best()

        return (
            best_history,
            best.chromosome.values.tolist(),
            best_positions,
            population_positions
        )