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
