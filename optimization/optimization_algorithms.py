import random
import time


BOARD_SIZE = 8


def calculate_conflicts(board):
    """
    Each column contains one queen.
    The value at each index represents its row.
    """

    conflicts = 0

    for col1 in range(BOARD_SIZE):
        for col2 in range(col1 + 1, BOARD_SIZE):

            row1 = board[col1]
            row2 = board[col2]

            # Same row or same diagonal
            if row1 == row2:
                conflicts += 1

            elif abs(row1 - row2) == abs(col1 - col2):
                conflicts += 1

    return conflicts


def generate_random_board():
    return [
        random.randint(0, BOARD_SIZE - 1)
        for _ in range(BOARD_SIZE)
    ]


def get_neighbors(board):
    neighbors = []

    for col in range(BOARD_SIZE):

        for row in range(BOARD_SIZE):

            if row != board[col]:

                new_board = board.copy()
                new_board[col] = row
                neighbors.append(new_board)

    return neighbors


# 1. Hill Climbing with Random Restarts
def hill_climbing(max_restarts=30):

    start_time = time.perf_counter()

    total_steps = 0
    history = []
    best_board = None
    best_conflicts = float("inf")

    for restart in range(max_restarts + 1):

        current = generate_random_board()
        current_conflicts = calculate_conflicts(current)

        history.append(current_conflicts)

        while True:

            neighbors = get_neighbors(current)

            best_neighbor = min(
                neighbors,
                key=calculate_conflicts
            )

            neighbor_conflicts = calculate_conflicts(
                best_neighbor
            )

            total_steps += 1

            if neighbor_conflicts >= current_conflicts:
                break

            current = best_neighbor
            current_conflicts = neighbor_conflicts

            history.append(current_conflicts)

        if current_conflicts < best_conflicts:

            best_board = current.copy()
            best_conflicts = current_conflicts

        if best_conflicts == 0:
            break

    execution_time = (
        time.perf_counter() - start_time
    ) * 1000

    return {
        "solution": best_board,
        "conflicts": best_conflicts,
        "success": best_conflicts == 0,
        "steps": total_steps,
        "history": history,
        "execution_time": execution_time
    }


# Genetic Algorithm helper functions
def calculate_fitness(board):
    return 28 - calculate_conflicts(board)


def selection(population):
    """
    Tournament selection chooses the fittest
    individual from a small random group.
    """

    candidates = random.sample(
        population,
        min(3, len(population))
    )

    return max(candidates, key=calculate_fitness).copy()


def crossover(parent1, parent2):

    point = random.randint(1, BOARD_SIZE - 1)

    child = (
        parent1[:point] +
        parent2[point:]
    )

    return child


def mutate(board, mutation_rate):

    new_board = board.copy()

    for col in range(BOARD_SIZE):

        if random.random() < mutation_rate:

            new_board[col] = random.randint(
                0, BOARD_SIZE - 1
            )

    return new_board


# 2. Genetic Algorithm
def genetic_algorithm(
    population_size=100,
    generations=200,
    mutation_rate=0.10,
    seed=42
):

    random_generator = random.Random(seed)

    # Use a local random generator for reproducibility
    population = [
        [
            random_generator.randint(0, BOARD_SIZE - 1)
            for _ in range(BOARD_SIZE)
        ]
        for _ in range(population_size)
    ]

    start_time = time.perf_counter()
    saved_state = random.getstate()
    random.seed(seed)


    history = []
    best_board = None
    best_conflicts = float("inf")
    generations_used = 0

    for generation in range(generations):

        population.sort(
            key=calculate_fitness,
            reverse=True
        )

        current_best = population[0]
        current_conflicts = calculate_conflicts(
            current_best
        )

        history.append(current_conflicts)
        generations_used = generation + 1

        if current_conflicts < best_conflicts:

            best_board = current_best.copy()
            best_conflicts = current_conflicts

        if best_conflicts == 0:
            break

        new_population = [
            population[0].copy(),
            population[1].copy()
        ]

        while len(new_population) < population_size:

            parent1 = selection(population)
            parent2 = selection(population)

            child = crossover(parent1, parent2)

            child = mutate(
                child,
                mutation_rate
            )

            new_population.append(child)

        population = new_population

    execution_time = (
        time.perf_counter() - start_time
    ) * 1000

    random.setstate(saved_state)

    return {
        "solution": best_board,
        "conflicts": best_conflicts,
        "success": best_conflicts == 0,
        "generations": generations_used,
        "history": history,
        "execution_time": execution_time
    }
