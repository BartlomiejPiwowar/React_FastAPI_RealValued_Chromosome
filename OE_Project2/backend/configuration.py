class Configuration:
    # ===== PROBLEM =====
    num_variables = 2
    min_value = -5.12
    max_value = 5.12

    # ===== GA PARAMS =====
    population_size = 100
    epochs = 200

    crossover_probability = 0.8
    mutation_probability = 0.05   # trochę większa dla real GA

    # ===== METHODS =====
    selection_method = "tournament"

    # dostępne:
    # arithmetic, linear, blx_alpha, alpha_beta, average
    crossover_method = "arithmetic"

    # dostępne:
    # uniform, gaussian
    mutation_method = "gaussian"

    # ===== EXTRA =====
    elitism_enabled = False