# Automated Numberlink Solver (ILP)
## Overview
This repository contains my final year Computer Science dissertation project at Cardiff University. It is a project in which I model under Integer Linear Programming rules open solvers such as CBC and HiGHS the logic puzzle "Numberlink,"

The system parses text-based puzzle configurations, translates the game rules into mathematical constraints, and utilizes solvers to find the optimal paths if there are any. It also utilises three different illegal loop removal techniques, MTZ, DFJ, and commodity flow.

## Tech Stack
* **Language: Python
* **Mathematical Modeling: PuLP
* **Solvers: CBC, HiGHS
* **Data Handling: Pandas

## Key Features
* **Custom Parser: Reads and translates Numberlink puzzles from .txt files into solvable grid arrays.
* **Mathematical Engine: Translates game rules into strict ILP constraints.
* **Automated Testing Suite: Capable of running single puzzles to show pathing, or batch-processing entire folders.
* **Performance Analytics: Automatically times execution and logs success rates, optimality, and speeds to a .csv file for data analysis.

## Repository Structure
* `/src` - Contains the core logic (parser.py, solver.py).
* `/data` - Contains the raw puzzle .txt files.
* `/analysis` - Contains scripts used to calculate averages and generate performance graphs.
* `/results` - Output .csv files and performance visualisations.

## How it works:
If a test in a singular puzzle is needed, with visualisation of the path taken, run python src/main.py, choosing the puzzle number and the solver called(the methodology chosen to deal with illegal loops). If a benchmarking test is needed with all the puzzles in the dataset, run python src/benchmark.py.
