from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  # <--- dodaj to
from pydantic import BaseModel

from genetic_algorithm import GeneticAlgorithm
from configuration import Configuration

app = FastAPI()

# ======== CORS =========
origins = [
    "http://localhost:3000",  # adres React
    "http://127.0.0.1:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       # dopuszczalne źródła
    allow_credentials=True,
    allow_methods=["*"],         # wszystkie metody POST, GET, OPTIONS
    allow_headers=["*"],
)
# ========================

class GARequest(BaseModel):
    population: int
    epochs: int
    mutation: float
    selection: str
    crossover: str
    mutation_method: str
    inversion: bool
    elitism: bool

@app.post("/run")
def run_ga(req: GARequest):
    # ustawienie konfiguracji
    Configuration.population_size = req.population
    Configuration.epochs = req.epochs
    Configuration.mutation_probability = req.mutation
    Configuration.selection_method = req.selection
    Configuration.crossover_method = req.crossover
    Configuration.mutation_method = req.mutation_method
    Configuration.inversion_enabled = req.inversion
    Configuration.elitism_enabled = req.elitism

    ga = GeneticAlgorithm()
    history, best, best_positions, population_positions = ga.run()

    return {
        "history": history,
        "best": best,
        "best_positions": best_positions,
        "population_positions": population_positions
    }