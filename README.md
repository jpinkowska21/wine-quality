# Wine Quality

## Project description

A simple machine learning project that predicts whether a wine is good (quality >= 6)
based on its physicochemical properties. The main goal is to demonstrate
data and experiment versioning with Git and DVC.

## Project structure

- `data/raw/` - original dataset (tracked by DVC)
- `data/processed/` - preprocessed data (tracked by DVC)
- `models/` - trained models (tracked by DVC)
- `src/` - source code (tracked by Git)

## Installation

Requires Python 3.12 or newer.

```bash
git clone https://github.com/jpinkowska21/wine-quality.git
cd wine-quality
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## How Git and DVC are used

- **Git** tracks source code, configuration files and DVC metadata.
- **DVC** tracks datasets and trained models.
- **DVC remote storage** is an Azure Blob Storage container with public read access.


## Dataset

Source: [Wine Quality, UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/186/wine+quality).
Each row is one wine: 11 physicochemical features (e.g. acidity, sugar, alcohol)
and a `quality` score. The file is `data/raw/winequality.csv`, separated by semicolons.

### Dataset versions

| Version | Content | Rows |
|---|---|---|
| `data-v1` | red wines only | 1599 |
| `data-v2` | red and white wines | 6497 (1599 + 4898) |

In `data-v2`, white wines were appended to the original file. The columns did not change.

### Downloading the data

The data is stored in a public Azure container, so no credentials are needed:

```bash
export AZURE_STORAGE_ANON=true
dvc pull
```

### Switching between dataset versions

```bash
git checkout data-v1    # or data-v2
dvc pull
```

To return to the latest version:

```bash
git checkout main
dvc pull
```

## Git workflow

- `main` - stable version of the project
- `dev` - integration branch
- `feature/preprocessing` - data preprocessing script
- `feature/training` - model training and evaluation script

Feature branches were merged into `dev`, and `dev` was merged into `main`.

## DVC pipeline

The pipeline is defined in `dvc.yaml` and has two stages:

- `preprocess` - removes duplicates and creates the target column `good`
- `train` - trains a random forest, evaluates it and saves the model and metrics

Run the pipeline and show the results:

```bash
dvc repro
dvc metrics show
```

Show the pipeline structure:

```bash
dvc dag
```

### Pipeline executions

| Run | Change | preprocess | train |
|---|---|---|---|
| 1 | first run | executed | executed |
| 2 | no changes | skipped | skipped |
| 3 | `n_estimators` changed from 100 to 200 | skipped | executed |

DVC compares the current files with the hashes saved in `dvc.lock`
and runs only the stages whose dependencies have changed.

## Experiments

Both experiments use the same code and parameters. Only the dataset version is different.

| | `experiment-v1` | `experiment-v2` |
|---|---|---|
| Dataset | `data-v1` (red wines) | `data-v2` (red and white wines) |
| Rows after preprocessing | 1359 | 5318 |
| Accuracy | 0.7721 | 0.7641 |
| F1 score | 0.7877 | 0.8175 |

Accuracy is similar in both experiments, while F1 is higher in `experiment-v2`.
Each experiment is evaluated on a test set taken from its own dataset version,
so the results are not directly comparable.

`experiment-v2` was created first, because the pipeline was developed on the latest data.
`experiment-v1` was then run on the branch `experiment/red-wine`.

### Restoring and reproducing an experiment

```bash
export AZURE_STORAGE_ANON=true
git checkout experiment-v1    # or experiment-v2
dvc pull
dvc repro --force
dvc metrics show
git status
```

Compare both experiments:

```bash
dvc metrics diff experiment-v1 experiment-v2
```

### Evidence of reproduction

The repository was cloned into a new directory, dependencies were installed from
`requirements.txt`, and data was downloaded from Azure without credentials.
Both experiments were run again with `dvc repro --force`:

| Experiment | Saved accuracy | Reproduced accuracy | `git status` after the run |
|---|---|---|---|
| `experiment-v1` | 0.7721 | 0.7721 | working tree clean |
| `experiment-v2` | 0.7641 | 0.7641 | working tree clean |

A clean working tree means that `metrics.json` and `dvc.lock` did not change,
so the data, model and metrics are identical. A fixed random seed (123) is used.
