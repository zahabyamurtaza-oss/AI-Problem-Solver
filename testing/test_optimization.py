from optimization.optimization_algorithms import (
    calculate_conflicts,
    calculate_fitness,
    hill_climbing,
    genetic_algorithm
)


def test_optimization():

    print("\n========== OPTIMIZATION TESTING ==========\n")

    # Test 1: Check a known valid 8-Queens solution
    valid_board = [0, 4, 7, 5, 2, 6, 1, 3]

    conflicts = calculate_conflicts(valid_board)

    assert conflicts == 0

    print("Test 1: Valid 8-Queens solution - PASSED")

    # Test 2: Check fitness calculation
    fitness = calculate_fitness(valid_board)

    assert fitness == 28

    print("Test 2: Fitness calculation - PASSED")

    # Test 3: Run Hill Climbing
    hill_result = hill_climbing(max_restarts=30)

    assert len(hill_result["solution"]) == 8
    assert 0 <= hill_result["conflicts"] <= 28

    assert (
        calculate_conflicts(hill_result["solution"])
        == hill_result["conflicts"]
    )

    print("Test 3: Hill Climbing execution - PASSED")

    # Test 4: Run Genetic Algorithm
    genetic_result = genetic_algorithm(
        population_size=100,
        generations=200,
        mutation_rate=0.10,
        seed=42
    )

    assert len(genetic_result["solution"]) == 8
    assert 0 <= genetic_result["conflicts"] <= 28

    assert (
        calculate_conflicts(genetic_result["solution"])
        == genetic_result["conflicts"]
    )

    print("Test 4: Genetic Algorithm execution - PASSED")

    # Display results
    print("\nHill Climbing Results")
    print("Solution:", hill_result["solution"])
    print("Conflicts:", hill_result["conflicts"])
    print("Success:", hill_result["success"])
    print("Steps:", hill_result["steps"])
    print(
        "Execution Time:",
        round(hill_result["execution_time"], 4),
        "ms"
    )

    print("\nGenetic Algorithm Results")
    print("Solution:", genetic_result["solution"])
    print("Conflicts:", genetic_result["conflicts"])
    print("Success:", genetic_result["success"])
    print("Generations:", genetic_result["generations"])
    print(
        "Execution Time:",
        round(genetic_result["execution_time"], 4),
        "ms"
    )

    print("\nAll optimization tests completed!")


if __name__ == "__main__":
    test_optimization()
