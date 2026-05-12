import numpy as np
from configuration import Configuration


def uniform_mutation(chromosome, prob):
    for i in range(len(chromosome)):
        if np.random.random() < prob:
            chromosome[i] = np.random.uniform(
                Configuration.min_value,
                Configuration.max_value
            )


def gaussian_mutation(chromosome, prob, sigma=0.1):
    for i in range(len(chromosome)):
        if np.random.random() < prob:
            chromosome[i] += np.random.normal(0, sigma)

            chromosome[i] = np.clip(
                chromosome[i],
                Configuration.min_value,
                Configuration.max_value
            )