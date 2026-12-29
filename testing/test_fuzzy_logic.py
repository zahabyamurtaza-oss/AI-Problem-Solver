
from fuzzy_logic.fuzzy_algorithms import (
    triangular_membership,
    fuzzify,
    calculate_priority,
    crisp_union,
    crisp_intersection,
    crisp_complement,
    fuzzy_union,
    fuzzy_intersection,
    fuzzy_complement
)


def run_tests():

    print("Testing Fuzzy Logic Module")

    # Test 1: Membership function
    assert triangular_membership(5, 0, 5, 10) == 1.0

    # Test 2: Fuzzification
    values = fuzzify(5)

    assert values["Medium"] == 1.0

    # Test 3: Fuzzy priority
    result = calculate_priority(9, 9)

    assert 0 <= result["priority_score"] <= 10
    assert result["category"] == "High Priority"

    # Test 4: Crisp union
    assert crisp_union({1, 2}, {2, 3}) == {1, 2, 3}

    # Test 5: Crisp intersection
    assert crisp_intersection({1, 2}, {2, 3}) == {2}

    # Test 6: Crisp complement
    assert crisp_complement({1, 2}, {1, 2, 3, 4}) == {3, 4}

    # Test 7: Fuzzy union uses maximum membership
    assert all(abs(a - b) < 1e-9 for a, b in zip(fuzzy_union([0.2, 0.7], [0.5, 0.4]), [0.5, 0.7]))

    # Test 8: Fuzzy intersection uses minimum membership
    assert all(abs(a - b) < 1e-9 for a, b in zip(fuzzy_intersection([0.2, 0.7], [0.5, 0.4]), [0.2, 0.4]))

    # Test 9: Fuzzy complement uses one minus membership
    assert all(abs(a - b) < 1e-9 for a, b in zip(fuzzy_complement([0.2, 0.7]), [0.8, 0.3]))

    print("All Fuzzy Logic Tests Passed Successfully!")


if __name__ == "__main__":
    run_tests()
