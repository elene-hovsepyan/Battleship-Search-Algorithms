# Battleship AI Playground

A modular Python Battleship application featuring interactive gameplay, multiple artificial intelligence strategies, reproducible simulations, AI-vs-AI tournaments, and automated statistical reporting.

The project was developed for the Artificial Intelligence course at the American University of Armenia.

## Authors

- Elene Hovsepyan
- Anna Khurshudyan
- Hmayak Paravyan
- Stepan Titanyan

---

## Project Overview

Battleship AI Playground explores how different artificial intelligence strategies perform in the classic Battleship game.

The project supports three main modes:

1. **Human vs AI** — play an interactive Battleship game against a selected AI strategy.
2. **Batch Simulation** — run hundreds or thousands of reproducible games to compare AI performance.
3. **AI vs AI Self-Play** — allow two AI agents to compete and analyze their win rates, accuracy, and move efficiency.

The application separates the game engine, interfaces, simulation logic, command-line tools, and statistical reporting into dedicated modules.

---

## Key Features

- Interactive Human vs AI gameplay using Pygame
- Modern launcher interface using CustomTkinter
- Nine AI configurations with increasing levels of complexity
- Probability heatmap visualization
- Bayesian belief-state sampling
- Hybrid probabilistic and Bayesian strategies
- AI-vs-AI tournament mode
- Headless command-line simulations
- Reproducible experiments using configurable random seeds
- Automated PDF reports and statistical plots
- Descriptive statistics and confidence intervals
- Shapiro–Wilk normality testing
- Win-rate analysis with Wilson confidence intervals

---

## AI Strategies

| AI Type | Strategy | Description |
|---|---|---|
| `None` | Random Move AI | Selects an unknown cell uniformly at random. |
| `0` | Constraint-Aware AI | Prioritizes neighboring cells after a successful hit. |
| `1` | No-Adjacency Rule AI | Avoids cells adjacent to ships that have already been sunk. |
| `2` | No-Singleton Ships AI | Uses parity-based filtering because the game contains no size-one ships. |
| `3` | Probabilistic Sampling AI | Creates a heatmap from possible placements of remaining ships. |
| `4` | Bayesian Belief Sampling AI | Samples valid fleet configurations consistent with known hits and misses. |
| `4.1` | Heuristic Bayesian AI | Adds heuristic weights to the Bayesian sampling strategy. |
| `5` | Probabilistic–Bayesian Hybrid | Uses probabilistic search early and Bayesian inference after useful evidence is found. |
| `5.1` | Probabilistic–Heuristic Bayesian Hybrid | Combines probabilistic search with heuristic Bayesian inference. |

The AI strategies are implemented in `src/Model_ENGINE.py`. :contentReference[oaicite:1]{index=1}

---

## Project Structure

```text
Battleship-AI/
│
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
│
└── src/
    ├── App_GUI.py
    ├── battleship_runner.py
    ├── Human_GUI.py
    ├── Model_ENGINE.py
    ├── Model_GUI.py
    ├── Statistics_OUTPUT.py
    │
    └── assets/
        └── ship.ico
```

### Module Responsibilities

| Module | Purpose |
|---|---|
| `App_GUI.py` | Main CustomTkinter launcher for all application modes |
| `Human_GUI.py` | Interactive Human vs AI Pygame interface |
| `Model_ENGINE.py` | Battleship rules, board state, ship placement, and AI strategies |
| `Model_GUI.py` | Visual batch simulation and AI-vs-AI interface |
| `Statistics_OUTPUT.py` | PDF reports, plots, confidence intervals, and statistical analysis |
| `battleship_runner.py` | Headless command-line runner for batch and self-play experiments |

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/elene-hovsepyan/elene-hovsepyan/Experience.git
cd REPOSITORY-NAME
```

Replace the URL with the actual repository URL.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

### Main Launcher

Run the complete graphical launcher:

```bash
python src/App_GUI.py
```

The launcher provides access to:

- Human vs AI
- Batch Simulation
- AI vs AI Simulation
- Statistical report generation
- Output-folder selection
- Live execution logs

---

## Human vs AI Controls

| Control | Action |
|---|---|
| Mouse click | Shoot at a selected enemy cell |
| Space | Pause or resume the game |
| Enter | Restart the game |
| Escape | Exit the game |

---

## Command-Line Usage

The command-line runner can execute experiments without opening graphical windows. :contentReference[oaicite:2]{index=2}

### Run one AI strategy

```bash
python src/battleship_runner.py batch \
  --ai 5.1 \
  --n 1000 \
  --sim_type reproducible \
  --seed 42 \
  --report \
  --out reports
```

### Compare all AI strategies

```bash
python src/battleship_runner.py batch \
  --ai all \
  --n 1000 \
  --sim_type reproducible \
  --seed 42 \
  --report \
  --out reports
```

### Run an AI-vs-AI tournament

```bash
python src/battleship_runner.py selfplay \
  --ai1 3 \
  --ai2 5.1 \
  --n 1000 \
  --sim_type reproducible \
  --seed 42 \
  --report \
  --out reports
```

### Supported AI values

```text
random
none
0
1
2
3
4
4.1
5
5.1
all
```

The `all` option is available only for batch simulations.

---

## Reproducibility

The project supports three simulation modes:

### `random`

No explicit seed is used. Every run may produce different ship placements and results.

### `academic`

The same seed is used for every simulation, creating the same initial conditions repeatedly.

### `reproducible`

The seed begins at the selected value and increases by one after every simulation. This produces varied but repeatable experiments.

---

## Statistical Reporting

The application can automatically generate reports for individual AI models, model comparisons, and AI-vs-AI tournaments.

Generated metrics include:

- Mean
- Median
- 10% trimmed mean
- Standard deviation
- Variance
- Interquartile range
- Quantiles
- Skewness
- Excess kurtosis
- Coefficient of variation
- 95% confidence interval
- Shapiro–Wilk normality test
- Win rates
- Wilson confidence intervals
- Shot accuracy
- Move-count distributions

Generated visualizations include:

- Move-count distribution plots
- Q–Q plots
- Mean-move comparison charts
- Boxplots
- AI-vs-AI move distributions
- Shot-contribution charts
- Accuracy comparisons

The reporting functionality is implemented in `src/Statistics_OUTPUT.py`. :contentReference[oaicite:3]{index=3}

Generated files are stored inside timestamped folders under:

```text
reports/
```

---

## Technologies Used

- Python
- NumPy
- SciPy
- Matplotlib
- Pygame
- CustomTkinter
- ReportLab
- Tkinter
- argparse

---

## Architecture

The project follows a layered design:

1. **Engine layer**  
   Handles ships, players, board state, moves, game rules, and AI strategies.

2. **Interface layer**  
   Provides the launcher, interactive game, and visual simulations.

3. **Command-line layer**  
   Runs automated experiments without opening GUI windows.

4. **Analytics layer**  
   Converts simulation results into statistical reports and visualizations.

This separation allows the same game engine to be reused across Human vs AI, batch simulation, and AI-vs-AI modes.

---

## Limitations

- Ship placement is generated automatically rather than selected manually by the player.
- Bayesian sampling may become computationally expensive because it examines many valid fleet configurations.
- AI strategies are identified using numeric values instead of a strategy registry or enumeration.
- Automated tests are not yet included.
- The project uses the rules and fleet configuration defined in the current implementation and may differ from other Battleship variants.

---

## Future Improvements

Possible future extensions include:

- Adding automated unit and integration tests
- Allowing players to place ships manually
- Replacing numeric AI identifiers with an enumeration or strategy registry
- Recording AI runtime and memory usage
- Adding parallel simulation support
- Exporting raw experiment results to CSV
- Creating an HTML results dashboard
- Improving accessibility and responsive GUI behavior
- Packaging the application as an installable Python package

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.