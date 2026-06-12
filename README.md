# Manual Credit Card Default Risk Scorer

This is a beginner-friendly Python portfolio project that builds a manual, rule-based credit card default risk scoring system using real credit card customer data.

The project reads customer records from a CSV file, calculates a risk score, assigns a risk level, recommends an action, and generates banking prompts that can be used in a GenAI / LLM workflow.

## Project Goal

The goal of this project is to practice Python fundamentals through a realistic banking and data science use case.

Instead of using machine learning libraries, this project focuses on building the logic manually with core Python. This helps understand how data is read, processed, scored, and exported step by step.

## What This Project Covers

This project covers the following Python topics:

* Variables
* Data types
* Operators
* if / elif / else
* Lists
* Dictionaries
* Nested data structures
* for loops
* Functions
* Parameters and return values
* try / except error handling
* CSV reading
* JSON writing
* pathlib
* Basic class structure
* Clean code principles
* Rule-based risk scoring
* Banking prompt generation

## Dataset

This project is designed to work with the **Default of Credit Card Clients** dataset.

Dataset sources:

* Kaggle: https://www.kaggle.com/datasets/uciml/default-of-credit-card-clients-dataset
* UCI Machine Learning Repository: https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients

The dataset file is **not included** in this repository.

To run the project, download the dataset manually and place the CSV file here:

```text
data/UCI_Credit_Card.csv
```

## Project Structure

```text
banking_ai_project/
│
├── data/
│   └── .gitkeep
│
├── outputs/
│   └── .gitkeep
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## How It Works

The project reads customer records from the CSV file and calculates a risk score using simple business rules.

The current version processes the first 5 customer records for learning and demonstration purposes.

## Risk Scoring Logic

The system starts each customer with a risk score of 0.

Then it applies the following rules:

```text
Low credit limit                → +20 points
Young age                       → +10 points
Late payment status             → +30 points
High bill amount with low payment → +25 points
Default next month              → +40 points
```

## Risk Levels

After calculating the risk score, the system assigns a risk level:

```text
0 - 29   → Low
30 - 69  → Medium
70+      → High
```

## Recommended Actions

The system also recommends an action based on the risk level:

```text
High   → Call customer immediately
Medium → Send reminder notification
Low    → No urgent action
```

## Outputs

The project generates the following output files locally:

```text
outputs/risk_results.txt
outputs/risk_results.json
outputs/banking_prompts.json
```

These generated output files are ignored by Git and are not included in the repository.

## Example Output

```text
Customer ID: 1 | Score: 100 | Level: High | Action: Call customer immediately
Customer ID: 2 | Score: 40 | Level: Medium | Action: Send reminder notification
Customer ID: 3 | Score: 25 | Level: Low | Action: No urgent action
```

## JSON Output Example

```json
[
    {
        "customer_id": 1,
        "limit_bal": 20000,
        "age": 24,
        "pay_0": 2,
        "bill_amt1": 3913,
        "pay_amt1": 0,
        "default_next_month": 1,
        "risk_score": 100,
        "risk_level": "High",
        "recommended_action": "Call customer immediately"
    }
]
```

## GenAI Prompt Builder

The project also creates banking prompts for each customer.

These prompts can be used as input for an LLM to generate short, professional explanations for banking customer representatives.

Example prompt:

```text
Customer 1 has a High default risk with a risk score of 100.

Customer profile:
- Credit limit: 20000
- Age: 24
- Latest payment status PAY_0: 2
- Latest bill amount: 3913
- Latest payment amount: 0
- Default next month: 1

Recommended action: Call customer immediately.

Write a short, professional explanation for a banking customer representative.
```

## How to Run

1. Download the dataset from Kaggle or UCI.
2. Place the CSV file inside the `data/` folder.
3. Make sure the file name is:

```text
UCI_Credit_Card.csv
```

4. Run the project:

```bash
python3 main.py
```

## Requirements

This project uses only Python standard library modules:

* csv
* json
* pathlib

No external Python packages are required.

## Important Note

This project is for learning and portfolio purposes.

It is not a production-ready credit risk model and should not be used for real financial decision-making.

## Author

Created by Tuba Çelik as part of a Python, Data Science, and GenAI learning journey.
