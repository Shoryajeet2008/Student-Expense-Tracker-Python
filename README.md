# Student Expense Tracker (Python – Milestone 2)

A modular Python CLI application built for university students to record daily expenses, enforce monthly budgets, and analyze category-wise spending habits. Developed as part of the Semester 1 Python Collaborative Project (CSAE101) at Bennett University.

---

## Team Members (B.Tech CSE 2026–27)
- **Shoryajeet Singh Sisodiya** – Problem Identification, Decision Tree Logic & Problem Decomposition
- **Dushyant Bairagi** – System Architecture, Object Modeling & Card Sorting
- **Akshansh Singh** – Testing, Documentation & Data Interpretation

---

## Problem Statement
University students often manage a fixed monthly allowance without an organized system to log daily purchases, causing small expenses to accumulate unnoticed. **Student Expense Tracker** solves this through a continuous `Record -> Categorize -> Compare -> Review` workflow with persistent local CSV storage.

---

## Key Features & Experiential Learning Integration
- **EL Activity 3 – Problem Decomposition:** Broken into isolated functional modules for adding, viewing, and deleting expenses, evaluating budget status, and generating analytics.
- **EL Activity 4 – Card Sorting:** Uses an O(n) dictionary hash-map to group expenses across five core categories (`Food`, `Travel`, `Study`, `Entertainment`, `Other`).
- **EL Activity 5 – Decision Tree Design:** Nested conditional logic classifying monthly budget utilization (`Healthy <60%`, `Moderate 60–84%`, `Warning >=85%`, `Critical >100%`) and computing the **Daily Safe-to-Spend** limit.
- **EL Activity 6 – Object Modeling:** Implements a `Transaction` base class (encapsulating private `__amount` with getter/setter validation) inherited by `StudentExpense` (method overriding/polymorphism).
- **EL Activity 7 – Data Interpretation:** Generates ranked category spending tables, percentage shares, visual terminal progress bars, and actionable top-spend insights.

---

## Repository Structure
- `expense_tracker.py` – Complete Python source code (OOP classes, decision tree, analytics, and CLI menu).
- `expenses.csv` – Sample and persistent local expense dataset (`₹6,240` across 5 categories against an `₹8,000` budget).

---

## How to Run
1. Ensure Python 3 is installed on your system.
2. Clone or download this repository and navigate into the folder:
   ```bash
   cd Student-Expense-Tracker-Python
python3 expense_tracker.py
