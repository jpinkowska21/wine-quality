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
