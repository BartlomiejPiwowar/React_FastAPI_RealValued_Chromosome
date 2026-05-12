from chromosome import Chromosome
from fitness_functions import fitness

class Individual:

    def __init__(self):
        self.chromosome = Chromosome()
        self.fitness = None

    def evaluate(self):
        self.fitness = fitness(self.chromosome.values)