# ARTI 303 – Programming for AI

| | |
|---|---|
| **Name** | Fatim Mohammed Alshabib |
| **Student ID** | 2250003113 |
| **Section** | AI01 |

My semester repository for the ARTI 303 labs (IAU, College of Computer Science and Information Technology).
Each lab is a notebook in `notebooks/`, developed on its own branch (`lab01`, `lab02`, …) and merged into
`main` with a pull request.

## Labs

| Lab | Notebook | Topic |
|---|---|---|
| 01 | [`notebooks/lab01.ipynb`](notebooks/lab01.ipynb) | Environment & Python Basics |
| 02 | [`notebooks/lab02.ipynb`](notebooks/lab02.ipynb) | Lists, Tuples, Sets & Dictionaries |
| 03 | [`notebooks/lab03.ipynb`](notebooks/lab03.ipynb) | Environments, Project Structure & Reliable Code |
| 04 | [`notebooks/lab04.ipynb`](notebooks/lab04.ipynb) | NumPy: Arrays and Vectors |
| 05 | [`notebooks/lab05.ipynb`](notebooks/lab05.ipynb) | Pandas: Making Broken Data Trustworthy |
| 06 | [`notebooks/lab06.ipynb`](notebooks/lab06.ipynb) | Data Visualization & EDA |
| 07 | [`notebooks/lab07.ipynb`](notebooks/lab07.ipynb) | Data Preprocessing for AI |
| 08 | [`notebooks/lab08.ipynb`](notebooks/lab08.ipynb) | PyTorch Tensors and Data Loading |
| 09 | [`notebooks/lab09.ipynb`](notebooks/lab09.ipynb) | Computing, Serialization, Autograd & Memory |
| 10 | [`notebooks/lab10.ipynb`](notebooks/lab10.ipynb) | Natural Language Processing |
| 11 | [`notebooks/lab11.ipynb`](notebooks/lab11.ipynb) | Image and Video Processing |
| 12 | [`notebooks/lab12.ipynb`](notebooks/lab12.ipynb) | Sequential Data: From a Messy Recording to Model-Ready Windows |

## Repository layout

| Folder / file | Holds |
|---|---|
| `notebooks/` | one notebook per lab |
| `src/` | reusable `.py` modules |
| `tests/` | automated tests (pytest) |
| `data/` | data files the notebooks create and read |
| `figures/` | saved charts |
| `docs/ai-log.md` | my AI usage log |
| `requirements.txt` | pinned packages for the whole repository |

`logs/` and `.venv/` are created when the notebooks run and are never committed (see `.gitignore`).

## Set up

Python 3.12 (see Lab 1). From the repository folder, in a terminal (Git Bash or PowerShell):

```bash
python -m venv .venv
source .venv/Scripts/activate      # Git Bash on Windows; macOS/Linux: source .venv/bin/activate
                                   # PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest tests/ -v
```

## Run the notebooks

Open the repository folder in VS Code, open a notebook in `notebooks/`, select the `.venv` interpreter,
then **Restart** and **Run All**. The included `.vscode/settings.json` runs notebooks from the repository
folder, so they read and write `data/`, `src/`, `tests/` and `figures/` at the top level.

Lab 10 downloads NLTK data and a Hugging Face tokenizer the first time it runs, so it needs internet once.
