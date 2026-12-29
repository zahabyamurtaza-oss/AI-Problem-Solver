import numpy as np


# Membership function
def triangular_membership(x, a, b, c):

    if x < a or x > c:
        return 0.0

    if a == b and x == a:
        return 1.0

    if b == c and x == c:
        return 1.0

    if x == b:
        return 1.0

    if x < b:
        return (x - a) / (b - a)

    return (c - x) / (c - b)


# Fuzzification
def fuzzify(value):

    return {
        "Low": triangular_membership(value, 0, 0, 5),
        "Medium": triangular_membership(value, 0, 5, 10),
        "High": triangular_membership(value, 5, 10, 10)
    }


# Fuzzy rule base
RULES = [
    ("Low", "Low", "Low"),
    ("Low", "Medium", "Low"),
    ("Low", "High", "Medium"),

    ("Medium", "Low", "Low"),
    ("Medium", "Medium", "Medium"),
    ("Medium", "High", "High"),

    ("High", "Low", "Medium"),
    ("High", "Medium", "High"),
    ("High", "High", "High")
]


# Fuzzy inference and defuzzification
def calculate_priority(urgency, importance):

    urgency_levels = fuzzify(urgency)
    importance_levels = fuzzify(importance)

    universe = np.linspace(0, 10, 101)

    output_memberships = {
        "Low": np.array([
            triangular_membership(x, 0, 0, 5)
            for x in universe
        ]),
        "Medium": np.array([
            triangular_membership(x, 0, 5, 10)
            for x in universe
        ]),
        "High": np.array([
            triangular_membership(x, 5, 10, 10)
            for x in universe
        ])
    }

    aggregated_output = np.zeros(len(universe))
    rule_results = []

    for urgency_label, importance_label, output_label in RULES:

        # AND operation uses minimum
        activation = min(
            urgency_levels[urgency_label],
            importance_levels[importance_label]
        )

        if activation > 0:

            clipped_output = np.minimum(
                output_memberships[output_label],
                activation
            )

            # Combine rules using maximum
            aggregated_output = np.maximum(
                aggregated_output,
                clipped_output
            )

            rule_results.append({
                "Urgency": urgency_label,
                "Importance": importance_label,
                "Output": output_label,
                "Activation": round(activation, 3)
            })

    # Centroid defuzzification
    total_membership = np.sum(aggregated_output)

    if total_membership == 0:
        crisp_priority = 0.0
    else:
        crisp_priority = float(
            np.sum(universe * aggregated_output)
            / total_membership
        )

    if crisp_priority < 3.5:
        category = "Low Priority"
    elif crisp_priority < 6.5:
        category = "Medium Priority"
    else:
        category = "High Priority"

    return {
        "priority_score": round(crisp_priority, 2),
        "category": category,
        "urgency_memberships": urgency_levels,
        "importance_memberships": importance_levels,
        "rules": rule_results,
        "universe": universe,
        "aggregated_output": aggregated_output
    }


# Crisp set operations
def crisp_union(set_a, set_b):

    return set(set_a).union(set(set_b))


def crisp_intersection(set_a, set_b):

    return set(set_a).intersection(set(set_b))


def crisp_complement(set_a, universe):

    return set(universe).difference(set(set_a))



# Fuzzy set operations (membership degrees are values from 0 to 1)
def fuzzy_union(set_a, set_b):
    """Return the pointwise maximum membership degree."""
    values_a = np.asarray(set_a, dtype=float)
    values_b = np.asarray(set_b, dtype=float)

    if values_a.shape != values_b.shape:
        raise ValueError("Fuzzy sets must have the same shape.")

    return np.maximum(values_a, values_b)


def fuzzy_intersection(set_a, set_b):
    """Return the pointwise minimum membership degree."""
    values_a = np.asarray(set_a, dtype=float)
    values_b = np.asarray(set_b, dtype=float)

    if values_a.shape != values_b.shape:
        raise ValueError("Fuzzy sets must have the same shape.")

    return np.minimum(values_a, values_b)


def fuzzy_complement(set_a):
    """Return the complement: one minus each membership degree."""
    values = np.asarray(set_a, dtype=float)

    if np.any(values < 0) or np.any(values > 1):
        raise ValueError("Membership degrees must be between 0 and 1.")

    return 1.0 - values
