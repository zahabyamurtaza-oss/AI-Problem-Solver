from search.search_algorithms import (
    GRID, START, GOAL, get_neighbors,
    compare_algorithms, movement_cost
)


def test_search_algorithms():

    results = compare_algorithms()

    print("\n========== SEARCH ALGORITHM TESTING ==========\n")

    for name, result in results.items():

        print("Algorithm:", name)
        print("Success:", result["success"])
        print("Nodes Explored:", result["nodes_explored"])
        print("Path Cost:", result["path_cost"])
        print("Execution Time:", round(result["execution_time"], 4), "ms")
        print("Path:", result["path"])

        assert result["success"], name
        if result["success"]:
            assert result["path"][0] == START
            assert result["path"][-1] == GOAL

            for i in range(len(result["path"]) - 1):
                assert result["path"][i + 1] in get_neighbors(
                    result["path"][i]
                )

            calculated_cost = sum(
                movement_cost(position)
                for position in result["path"][1:]
            )

            assert calculated_cost == result["path_cost"]

            print("Path Validation: PASSED")
        else:
            print("Path Validation: No solution found")

        print("---------------------------------------------")

    print("\nAll search algorithm tests completed.")


if __name__ == "__main__":
    test_search_algorithms()
