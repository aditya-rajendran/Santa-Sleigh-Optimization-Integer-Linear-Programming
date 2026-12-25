# Santa’s Sleigh Optimization

Advanced Algorithms · Christmas bonus assignment · 0/1 multidimensional knapsack

Santa has one trip. Each child requests one indivisible gift. Maximize the sum of niceness scores of children served while respecting weight and volume limits. Price is part of the story only.

**Starter project.** The GUI opens a placeholder. The model and Python logic are exercises. Search for your role with Ctrl+Shift+F, for example `TODO P2`. Each teammate implements, tests and presents their own work.

## Pick your branch and first task

| Role | Branch | Start here | Finish with |
|---|---|---|---|
| P1 | feature/gmpl-model | [Model](model/santa.mod) and [instance](data/example.dat) | Write the ILP in [P1 notes](docs/P1.md), run GLPK and compare all seven rows |
| P2 | feature/data-generation | [Validation](src/validator.py) and [data writer](src/data_generator.py) | Extend [tests](tests/test_data.py) and [P2 notes](docs/P2.md) |
| P3 | feature/solver-integration | [Parser](src/solution_parser.py) and [solver](src/solver.py) | Extend [tests](tests/test_solver.py) and [P3 notes](docs/P3.md) |
| P4 | feature/gui | [Window](src/gui.py) and [entry point](main.py) | Test form, results and reset. Prepare [P4 notes](docs/P4.md) |

## Setup

Install Git, Python 3.10+ with Tk and GLPK. No pip dependencies.

- Windows users can install [Git](https://git-scm.com/downloads/win), [Python](https://www.python.org/downloads/windows/) with Tcl/Tk, and [WinGLPK](https://sourceforge.net/projects/winglpk/). Add the folder containing glpsol.exe to PATH and reopen the terminal.
- On Ubuntu use `sudo apt update && sudo apt install git python3 python3-tk glpk-utils`. Replace python with python3 below.

After accepting the GitHub invitation, clone the repo using its HTTPS URL. Open the cloned folder in VS Code. Run these commands in the project root.

```sh
git --version
python --version
python -m tkinter
glpsol --version
python -m unittest discover -v
python main.py
```

Close each window to continue. Initially one fixture check passes and four tests skip unfinished functions. Before submitting, remove the skip handlers and require all tests to pass.

## Git workflow

Start from an updated main. Replace the P1 branch below with your own branch. Use -c only the first time.

```sh
git switch main
git pull --ff-only
git switch -c feature/gmpl-model
```

After editing, check git status and stage your files. For example, P1 runs

```sh
git status
git add model/santa.mod data/example.dat docs/P1.md
git commit -m "Implement sleigh model and document ILP"
git push -u origin HEAD
```

Open a pull request into main. Include a test result and ask one teammate to review. To bring merged changes into your branch, commit your work, run `git fetch origin` and then `git merge origin/main`.

## Shared agreement

Use [contracts.py](src/contracts.py) for exact keys and types. Coordinate changes to it first.

1. P4 passes a list of Child dictionaries without IDs and two numeric capacities to P3's optimize. Reject an empty list in the form. Keep row order fixed while solving.
2. P3 calls P2's assign_ids and generate_data in a fresh temporary directory. P2 validates the inputs even when invoked outside the GUI. Raise ValueError for bad inputs. IDs follow row order from C1. Names and gift labels stay in Python.
3. P1 uses I, w, v, n, W and V as in the example. Write solution.csv with one 0 or 1 per child. [Expected output](data/expected.csv) is a test fixture only.
4. P3 runs glpsol with the temporary working directory. Use --write solution.raw to check the MIP status before trusting the CSV. Raise RuntimeError for solver failures. Return Result from optimize.
5. P4 displays selected and excluded rows plus totals. Use [the demo data](data/children.csv) and the example result in tests/test_solver.py for independent UI work. Remove mock results before merging.

## Classroom demo

Once P1 finishes, run the model directly from the project root.

```sh
glpsol --model model/santa.mod --data data/example.dat
```

Run the completed app with `python main.py`. Load the example, solve, change the limits and solve again.

| kg | L | Expected result |
|---:|---:|---|
| 20 | 100 | Alice, David, Emma, Felix and Grace. Score 34, 12 kg, 67 L |
| 37 | 222 | All seven. Score 45 |
| 0 | 0 | No gifts. Score 0 |
| 1 | 2 | Alice only. Score 10 |
| 100 | 10 | Alice and David. Score 13 |

Also try duplicate names, a score of 11 and a negative weight. Each person presents their own notes and demonstrates their component.
