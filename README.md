# Smart Delivery Planner — ACAP Python scaffold

Python 3.10+. A–E are mandatory; F1–F3 are mandatory; F4 is specified and F5–F7 are optional in the supplied brief.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
python -m pip install -e '.[dev]'
pytest
```

NumPy is available only for data handling; implement algorithms in ordinary Python, as required by the brief. Matplotlib is used only for plots.

## Generate reproducible data
```bash
python scripts/generate_data.py --output data/generated --seed 2026
```
Default sizes: 8, 10, 12, 15, 20, 100, 1000, 10000. The manifest records each seed. A noisy-address dataset is also generated.

## Run benchmarks
```bash
python scripts/run_benchmarks.py --output results --repeats 30
```
Register completed benchmark functions in `src/smart_delivery/benchmarks/tasks.py`. The runner warms up, measures with `time.perf_counter`, repeats, and exports raw/summary JSON and CSV. Add plots using `utils/plotting.py`.

## Where to code
Open `src/smart_delivery/modules/module_<letter>/`. Each task has its own file and a documented function signature. Replace `NotImplementedError` with your implementation. Tests for unfinished algorithms are explicitly skipped; replace the corresponding test slots with real assertions as you implement each task.

## Structure
- `model.py`, `io.py`, `generation.py`: common data model and instance IO/generation.
- `utils/`: validation, graph, metrics, statistics, plotting.
- `modules/module_a` … `module_f`: A1–F7 task files.
- `benchmarks/`: timing framework and task registry.
- `tests/`: shared utility tests and five test slots per module.
- `scripts/`: data generation and benchmark CLI.

The assignment asks for at least five tests per module, including edge cases and cross-checks; the scaffold provides five named slots per module, which must be filled with meaningful assertions before submission. Exact TSP should be cross-checked against Held–Karp for small instances; knapsack against DP. Report means, standard deviations and 95% confidence intervals, not single timings.
