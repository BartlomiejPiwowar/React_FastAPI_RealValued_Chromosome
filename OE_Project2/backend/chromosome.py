import numpy as np
from configuration import Configuration

class Chromosome:

    def __init__(self):
        self.values = np.random.uniform(
            Configuration.min_value,
            Configuration.max_value,
            Configuration.num_variables
        )

    def decode(self):
        return self.values