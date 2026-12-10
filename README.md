# Set 02A – Streamlit Financial Utilities

A GitHub-ready Python/Streamlit project based on the Galgotias University
Y1UD102B practical examination (Set 02A, CO1).

The dashboard combines the two financial-processing exercises in the supplied
practical paper:

1. Electricity Billing & Slab Rate Calculator
2. Personal Expense Tracker

## Features

### Electricity Billing

- Accepts monthly electricity consumption in kWh.
- Uses progressive slab rates:
  - First 100 units: ₹1.50 per unit
  - Next 100 units: ₹2.00 per unit
  - Above 200 units: ₹3.00 per unit
- Displays itemized slab charges.
- Applies a 10% surcharge when the base bill is **greater than ₹500**.
- Rejects negative unit values.

### Personal Expense Tracker

- Accepts comma-separated expense amounts.
- Calculates total expenditure.
- Classifies spending:
  - Low: total below ₹2,000
  - Moderate: ₹2,000 through ₹5,000 (inclusive)
  - High: total above ₹5,000
- Rejects negative expenses and invalid text input.

## Project structure

```text
Set_02A_Streamlit_Full_Project/
├── app.py
├── electricity.py
├── expense_tracker.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
└── tests/
    ├── test_electricity.py
    └── test_expense_tracker.py
```

## Requirements

- Python 3.9 or newer
- pip

## Setup and run

### 1. Open the project folder

```bash
cd Set_02A_Streamlit_Full_Project
```

### 2. Create and activate a virtual environment

Windows:

```bash
python -m venv .venv
.venv\\Scripts\\activate
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start Streamlit

```bash
streamlit run app.py
```

Streamlit will print a local URL (normally `http://localhost:8501`) in the
terminal and open the application in your browser.

## Run tests

```bash
pytest -q
```

## Example checks

### Electricity bill

| Units | Base bill |
|---:|---:|
| 100 | ₹150.00 |
| 101 | ₹152.00 |
| 150 | ₹250.00 |
| 200 | ₹350.00 |
| 201 | ₹353.00 |
| 250 | ₹500.00 |

The surcharge is applied only when the base bill is above ₹500. For example,
251 units produces a base bill of ₹503.00, a surcharge of ₹50.30, and a final
bill of ₹553.30.

### Expense tracker

| Expenses | Total | Category |
|---|---:|---|
| 450, 1200, 850 | ₹2,500 | Moderate Spending (Balanced) |
| 500, 300 | ₹800 | Low Spending (High Savings) |
| 3000, 2500 | ₹5,500 | High Spending (Review Budget) |

## Git and GitHub

Create an empty repository on GitHub, then run these commands from this folder.
Replace the URL with your own repository URL.

```bash
git init
git add .
git commit -m "Add Set 02A Streamlit financial utilities"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

To check the configured remote:

```bash
git remote -v
```

## Security

- Do not commit `.env` files, passwords, tokens, API keys, or Streamlit secrets.
- `.gitignore` excludes common secret and local-environment files.
- If a secret is accidentally committed, removing the file in a later commit
  does not make the exposed secret safe; rotate/revoke it.

## Notes

This is an educational project. Electricity rates and surcharge rules follow
the supplied practical-paper exercise and are not a real utility tariff.
