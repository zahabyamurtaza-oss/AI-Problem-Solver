import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from ui_theme import page_header, section_header, style_axis
from fuzzy_logic.fuzzy_algorithms import (
    fuzzify,
    calculate_priority,
    crisp_union,
    crisp_intersection,
    crisp_complement,
    fuzzy_union,
    fuzzy_intersection,
    fuzzy_complement
)


def show_fuzzy_page():
    page_header(
        "Fuzzy Logic & Decision-Making",
        "Determine task priority using fuzzy membership values and IF–THEN rules."
    )

    section_header(
        "Input values",
        "Set urgency and importance on a scale from 0 to 10."
    )

    c1, c2 = st.columns(2)
    with c1:
        urgency = st.slider("Task urgency", 0, 10, 7)
    with c2:
        importance = st.slider("Task importance", 0, 10, 8)

    if st.button("Calculate task priority", type="primary"):
        st.session_state.fuzzy_result = calculate_priority(
            urgency, importance
        )
        st.session_state.fuzzy_inputs = {
            "urgency": urgency,
            "importance": importance
        }

    if "fuzzy_result" in st.session_state:
        result = st.session_state.fuzzy_result
        inputs = st.session_state.fuzzy_inputs

        st.divider()
        section_header(
            "Fuzzification",
            "Crisp input values converted into Low, Medium and High membership degrees."
        )

        urgency_values = fuzzify(inputs["urgency"])
        importance_values = fuzzify(inputs["importance"])

        membership_table = pd.DataFrame([
            {
                "Input": "Urgency",
                **{key: round(value, 3) for key, value in urgency_values.items()}
            },
            {
                "Input": "Importance",
                **{key: round(value, 3) for key, value in importance_values.items()}
            }
        ])

        st.dataframe(
            membership_table,
            width="stretch",
            hide_index=True,
            row_height=48
        )

        section_header(
            "Fuzzy rule evaluation",
            "The AND operation uses minimum membership; activated outputs are aggregated using maximum."
        )

        if result["rules"]:
            st.dataframe(
                pd.DataFrame(result["rules"]),
                width="stretch",
                hide_index=True,
                row_height=44
            )
        else:
            st.caption("No fuzzy rules were activated for these inputs.")

        section_header(
            "Final decision",
            "Centroid defuzzification converts the aggregated output into a crisp score."
        )

        col1, col2 = st.columns(2)
        col1.metric("Priority score", result["priority_score"])
        col2.metric("Priority category", result["category"])
        st.success(f"Recommended task priority: {result['category']}")

        section_header("Fuzzy output visualization")

        x = result["universe"]
        fig, ax = plt.subplots(figsize=(10, 4.8))
        ax.plot(
            x, [max(0, 1 - value / 5) for value in x],
            label="Low", color="#3157C8", linewidth=2.3
        )
        ax.plot(
            x, [max(0, 1 - abs(value - 5) / 5) for value in x],
            label="Medium", color="#0F8B8D", linewidth=2.3
        )
        ax.plot(
            x, [max(0, min(1, (value - 5) / 5)) for value in x],
            label="High", color="#D97706", linewidth=2.3
        )
        ax.fill_between(
            x, result["aggregated_output"],
            color="#7C91D9", alpha=0.30, label="Aggregated output"
        )
        ax.axvline(
            result["priority_score"], color="#C2415D",
            linestyle="--", linewidth=2, label="Final score"
        )
        style_axis(
            ax, "Priority membership functions",
            "Priority score", "Membership degree"
        )
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 1.05)
        ax.legend(frameon=False, ncol=2, fontsize=9)
        fig.tight_layout()
        st.pyplot(fig, width="stretch")
        plt.close(fig)

    st.divider()
    section_header(
        "Crisp set operations",
        "Crisp sets use ordinary membership: an element is either included or excluded."
    )

    set_a = {1, 2, 3, 4}
    set_b = {3, 4, 5, 6}
    universe = {1, 2, 3, 4, 5, 6, 7}

    col1, col2, col3 = st.columns(3)
    col1.metric("A ∪ B", str(sorted(crisp_union(set_a, set_b))))
    col2.metric("A ∩ B", str(sorted(crisp_intersection(set_a, set_b))))
    col3.metric(
        "A complement",
        str(sorted(crisp_complement(set_a, universe)))
    )

    st.divider()
    section_header(
        "Fuzzy set operations",
        "Fuzzy operations work on membership degrees between 0 and 1."
    )

    fuzzy_universe = list(range(11))
    fuzzy_set_a = [fuzzify(value)["Low"] for value in fuzzy_universe]
    fuzzy_set_b = [fuzzify(value)["Medium"] for value in fuzzy_universe]

    fuzzy_union_values = fuzzy_union(fuzzy_set_a, fuzzy_set_b)
    fuzzy_intersection_values = fuzzy_intersection(fuzzy_set_a, fuzzy_set_b)
    fuzzy_complement_values = fuzzy_complement(fuzzy_set_a)

    st.markdown(
        "**Example sets:** A is the Low membership function and B is the "
        "Medium membership function, evaluated at values 0 through 10."
    )

    fuzzy_table = pd.DataFrame({
        "Input": fuzzy_universe,
        "Set A (Low)": [round(value, 2) for value in fuzzy_set_a],
        "Set B (Medium)": [round(value, 2) for value in fuzzy_set_b],
        "Union (max)": [round(value, 2) for value in fuzzy_union_values],
        "Intersection (min)": [
            round(value, 2) for value in fuzzy_intersection_values
        ],
        "Complement of A": [
            round(value, 2) for value in fuzzy_complement_values
        ]
    })

    st.dataframe(
        fuzzy_table,
        width="stretch",
        hide_index=True,
        row_height=42
    )

    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.plot(
        fuzzy_universe, fuzzy_set_a,
        label="Set A: Low", color="#3157C8", linewidth=2
    )
    ax.plot(
        fuzzy_universe, fuzzy_set_b,
        label="Set B: Medium", color="#0F8B8D", linewidth=2
    )
    ax.plot(
        fuzzy_universe, fuzzy_union_values,
        label="Union: max(A, B)", color="#D97706", linewidth=2
    )
    ax.plot(
        fuzzy_universe, fuzzy_intersection_values,
        label="Intersection: min(A, B)", color="#7C3AED", linewidth=2
    )
    ax.plot(
        fuzzy_universe, fuzzy_complement_values,
        label="Complement: 1 - A", color="#C2415D",
        linewidth=2, linestyle="--"
    )
    style_axis(
        ax, "Fuzzy set operations",
        "Input value", "Membership degree"
    )
    ax.set_xticks(fuzzy_universe)
    ax.set_ylim(-0.05, 1.05)
    ax.legend(frameon=False, ncol=2, fontsize=9)
    fig.tight_layout()
    st.pyplot(fig, width="stretch")
    plt.close(fig)

    with st.expander("Fuzzy logic concepts"):
        st.markdown("""
        **Crisp set:** An element either belongs to a set or does not.

        **Fuzzy set:** An element has a membership degree between 0 and 1.

        **Fuzzy union:** Uses the maximum membership degree:
        μ(A ∪ B) = max(μA, μB).

        **Fuzzy intersection:** Uses the minimum membership degree:
        μ(A ∩ B) = min(μA, μB).

        **Fuzzy complement:** Subtracts the membership degree from 1:
        μ(not A) = 1 - μA.

        **Fuzzification:** Converts crisp inputs into membership degrees.

        **Fuzzy rules:** IF–THEN statements used to make decisions.

        **Aggregation:** Combines the outputs of activated rules.

        **Defuzzification:** Converts the fuzzy output into one crisp value.
        """)
