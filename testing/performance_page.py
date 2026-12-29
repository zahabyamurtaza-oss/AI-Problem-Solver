import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from ui_theme import page_header, section_header, style_axis
from testing.run_all_tests import run_all_tests
from testing.accuracy import run_accuracy
from testing.performance_metrics import run_memory_benchmarks


def show_performance_page():
    page_header(
        "Performance Evaluation",
        "Run automated tests and compare execution and memory measurements for the implemented AI techniques."
    )

    section_header(
        "Automated testing",
        "Each test module runs independently; its result and execution time are recorded."
    )

    if st.button("Run all tests", type="primary"):
        with st.spinner("Running project tests..."):
            st.session_state.test_results = run_all_tests()
        st.success("Testing process completed.")

    if "test_results" in st.session_state:
        results = st.session_state.test_results
        passed = sum(1 for item in results if item["Status"] == "PASSED")
        other = len(results) - passed

        col1, col2, col3 = st.columns(3)
        col1.metric("Test modules", len(results))
        col2.metric("Passed", passed)
        col3.metric("Failed / other", other)

        summary = pd.DataFrame([
            {
                "Test module": item["Module"],
                "Status": item["Status"],
                "Execution time (seconds)": item["Execution Time (seconds)"]
            }
            for item in results
        ])

        st.dataframe(
            summary,
            width="stretch",
            hide_index=True,
            row_height=46
        )

        if passed == len(results):
            st.success("All available test modules passed.")
        else:
            st.warning("Review the failed test output below before submission.")

        for item in results:
            with st.expander(f"{item['Module']} · {item['Status']}"):
                st.caption(
                    f"Execution time: {item['Execution Time (seconds)']} seconds"
                )
                if item["Output"]:
                    st.code(item["Output"])
                if item["Errors"]:
                    st.error(item["Errors"])

        st.download_button(
            "Download test results (CSV)",
            data=summary.to_csv(index=False),
            file_name="AI_CCP_Test_Results.csv",
            mime="text/csv"
        )

        fig, ax = plt.subplots(figsize=(8, 4))
        ax.bar(
            summary["Test module"].str.replace(
                "testing.test_", "", regex=False
            ),
            summary["Execution time (seconds)"],
            color="#3157C8",
            width=0.6
        )
        style_axis(
            ax, "Automated test execution time",
            "Test module", "Seconds"
        )
        ax.tick_params(axis="x", rotation=20)
        fig.tight_layout()
        st.pyplot(fig, width="stretch")
        plt.close(fig)

    st.divider()
    section_header(
        "Memory consumption evaluation",
        "Measure peak Python memory traced while representative algorithms execute."
    )

    st.caption(
        "Memory is reported in KiB (1 KiB = 1,024 bytes). "
        "This is peak traced Python allocation for each run, not total computer RAM "
        "or the complete Streamlit process memory."
    )

    if st.button("Run memory evaluation", type="primary"):
        with st.spinner(
            "Measuring memory use for search, game, optimization and fuzzy algorithms..."
        ):
            st.session_state.memory_results = run_memory_benchmarks()
        st.success("Memory evaluation completed.")

    if "memory_results" in st.session_state:
        memory_frame = pd.DataFrame(st.session_state.memory_results)

        st.dataframe(
            memory_frame,
            width="stretch",
            hide_index=True,
            row_height=44
        )

        fig, ax = plt.subplots(figsize=(11, 5.5))
        ax.bar(
            memory_frame["Algorithm"],
            memory_frame["Peak traced memory (KiB)"],
            color="#0F8B8D",
            width=0.65
        )
        style_axis(
            ax, "Peak traced memory by algorithm",
            "Algorithm", "Peak traced memory (KiB)"
        )
        ax.tick_params(axis="x", rotation=35, labelsize=9)
        fig.tight_layout()
        st.pyplot(fig, width="stretch")
        plt.close(fig)

        st.download_button(
            "Download memory evaluation (CSV)",
            data=memory_frame.to_csv(index=False),
            file_name="AI_CCP_Memory_Evaluation.csv",
            mime="text/csv"
        )

    st.divider()
    section_header("Decision-making accuracy", "Measured from the project's own code. Takes a few seconds.")
    if st.button("Run accuracy evaluation", type="primary"):
        with st.spinner("Evaluating..."):
            st.session_state.accuracy = run_accuracy()
    if "accuracy" in st.session_state:
        for title, rows in st.session_state.accuracy.items():
            st.markdown(f"**{title}**")
            st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)
    st.divider()
    section_header(
        "Algorithm evaluation measures",
        "The following measures are collected by the corresponding AI modules."
    )

    data = pd.DataFrame([
        {
            "AI module": "Intelligent Agents",
            "Evaluation measures": "Steps taken, goal reached, solution quality"
        },
        {
            "AI module": "Search Algorithms",
            "Evaluation measures": "Execution time, nodes explored, path cost, peak traced memory"
        },
        {
            "AI module": "Game Playing",
            "Evaluation measures": "Decision nodes, execution time, game result, peak traced memory"
        },
        {
            "AI module": "Optimization",
            "Evaluation measures": "Conflicts, steps or generations, execution time, peak traced memory"
        },
        {
            "AI module": "Fuzzy Logic",
            "Evaluation measures": "Membership degrees, priority score, final decision, peak traced memory"
        }
    ])

    st.dataframe(
        data,
        width="stretch",
        hide_index=True,
        row_height=48
    )

    st.info(
        "Use the comparison controls in each AI module to review its algorithm-specific "
        "results. The memory evaluation above provides an additional measured "
        "comparison using the same representative test inputs."
    )
