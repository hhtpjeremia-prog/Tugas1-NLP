# Indonesian Fintech App-Review Sentiment Analysis

Sentiment classification project for Indonesian fintech Google Play Store reviews, built during the AWS AI Academy Intermediate Cohort (Jul to Sep 2026).

## Overview

The project classifies Indonesian user reviews into three sentiment classes (`positif`, `netral`, `negatif`) across 10 fintech applications (`Dana`, `GoPay`, `OVO`, `Jago`, `SeaBank`, `Neobank`, `Allo Bank`, `Blu`, `Kredivo`, `BCA Mobile`).

### Models and Results

- **TF-IDF + SVM**
- **BiLSTM + attention + FastText**
- **CNN + Word2Vec**
- **Best ensemble:** 92.80% test accuracy and 0.9255 macro F1

## Project Structure

```text
Tugas1-NLP/
├── models/                     # Trained model weights and vectorizers (.pt, .joblib; git-ignored)
├── notebooks/
│   └── notebook_sentimen.ipynb # Training, evaluation, and ensemble experiments
├── refdata/
│   └── dataset.csv             # Scraped review dataset (git-ignored)
├── reports/
│   └── figures/                # Evaluation plots and visual outputs
├── requirements/
│   └── requirements.txt        # Python dependencies
├── src/
│   ├── __init__.py
│   └── scraping.py             # Google Play Store review scraper
├── test/
│   └── conftest.py             # Pytest path configuration
├── .editorconfig
├── .gitattributes
├── .gitignore
├── pyproject.toml
└── README.md
```

## Setup

1. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements/requirements.txt
   ```

3. Run the review scraper (optional, if regenerating data):

   ```powershell
   python src/scraping.py
   ```

4. Open `notebooks/notebook_sentimen.ipynb` in Jupyter or VS Code to run preprocessing, model training, and evaluation.
