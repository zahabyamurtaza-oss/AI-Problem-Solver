import subprocess
import sys
import time
import json

from pathlib import Path
from datetime import datetime


PROJECT_ROOT = Path(__file__).resolve().parents[1]

TEST_MODULES = [
    "testing.test_search_algorithms",
    "testing.test_game_algorithms",
    "testing.test_optimization",
    "testing.test_fuzzy_logic",
    "testing.test_puzzle"
]


def run_all_tests():

    results = []

    for module in TEST_MODULES:

        start_time = time.perf_counter()

        try:

            process = subprocess.run(
                [sys.executable, "-m", module],
                cwd=PROJECT_ROOT,
                capture_output=True,
                text=True,
                timeout=120
            )

            execution_time = time.perf_counter() - start_time

            results.append({
                "Module": module,
                "Status": "PASSED" if process.returncode == 0 else "FAILED",
                "Execution Time (seconds)": round(execution_time, 4),
                "Output": process.stdout.strip(),
                "Errors": process.stderr.strip()
            })

        except subprocess.TimeoutExpired:

            results.append({
                "Module": module,
                "Status": "TIMEOUT",
                "Execution Time (seconds)": 120,
                "Output": "",
                "Errors": "Test exceeded the 120-second time limit."
            })

        except Exception as error:

            results.append({
                "Module": module,
                "Status": "ERROR",
                "Execution Time (seconds)": 0,
                "Output": "",
                "Errors": str(error)
            })

    results_folder = PROJECT_ROOT / "results"
    results_folder.mkdir(exist_ok=True)

    report = {
        "Test Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Results": results
    }

    report_path = results_folder / "test_results.json"

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return results


if __name__ == "__main__":
    for item in run_all_tests():
        print(item["Module"], item["Status"])
