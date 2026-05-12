import tkinter as tk
from tkinter import ttk

from configuration import Configuration
from genetic_algorithm import GeneticAlgorithm
from plotter import plot_fitness, plot_rastrigin_3d


class GAForm:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("Genetic Algorithm - Rastrigin")

        self.create_widgets()

        self.root.mainloop()

    def create_widgets(self):

        tk.Label(self.root, text="Population").grid(row=0, column=0)

        self.population = tk.Entry(self.root)
        self.population.insert(0, "100")
        self.population.grid(row=0, column=1)

        tk.Label(self.root, text="Epochs").grid(row=1, column=0)

        self.epochs = tk.Entry(self.root)
        self.epochs.insert(0, "200")
        self.epochs.grid(row=1, column=1)

        tk.Label(self.root, text="Mutation").grid(row=2, column=0)

        self.mutation = tk.Entry(self.root)
        self.mutation.insert(0, "0.01")
        self.mutation.grid(row=2, column=1)

        tk.Label(self.root, text="Selection").grid(row=3, column=0)

        self.selection = ttk.Combobox(
            self.root,
            values=["tournament", "roulette", "best"]
        )

        self.selection.current(0)
        self.selection.grid(row=3, column=1)

        tk.Label(self.root, text="Crossover").grid(row=4, column=0)

        self.crossover = ttk.Combobox(
            self.root,
            values=["single_point", "two_point", "uniform", "grain"]
        )

        self.crossover.current(0)
        self.crossover.grid(row=4, column=1)

        button = tk.Button(
            self.root,
            text="Run GA",
            command=self.run_ga
        )

        button.grid(row=5, column=0, columnspan=2, pady=10)

    def run_ga(self):

        Configuration.population_size = int(self.population.get())
        Configuration.epochs = int(self.epochs.get())
        Configuration.mutation_probability = float(self.mutation.get())

        Configuration.selection_method = self.selection.get()
        Configuration.crossover_method = self.crossover.get()

        ga = GeneticAlgorithm()

        history, best = ga.run()

        plot_fitness(history)

        plot_rastrigin_3d(best)