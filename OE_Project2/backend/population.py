from individual import Individual
from configuration import Configuration


class Population:

    def __init__(self):

        self.individuals = [Individual() for _ in range(Configuration.population_size)]

    def evaluate(self):

        for ind in self.individuals:
            ind.evaluate()

    def best(self):

        return max(self.individuals, key=lambda x: x.fitness)