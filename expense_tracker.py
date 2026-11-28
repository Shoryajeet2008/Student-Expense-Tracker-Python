import csv
import os
from datetime import datetime

DATA_FILE = "expenses.csv"


# =====================================================================
# EL ACTIVITY 6: OBJECT MODELING (Encapsulation & Inheritance)
# =====================================================================
class Transaction:
    """Base class demonstrating encapsulation for financial records."""

    def __init__(self, amount, category, date, note=""):
        self.__amount = 0.0  # Private attribute (Encapsulation)
        self.set_amount(amount)
        self.category = category.strip().title()
        self.date = date
        self.note = note.strip()

    def get_amount(self):
        return self.__amount

    def set_amount(self, amount):
        if float(amount) <= 0:
            raise ValueError("Expense amount must be greater than ₹0.")
        self.__amount = round(float(amount), 2)

    def get_summary(self):
        return f"[{self.date}] {self.category}: ₹{self.__amount:.2f} ({self.note})"


class StudentExpense(Transaction):
    """Subclass inheriting from Transaction with student-specific tagging."""

    VALID_CATEGORIES = ["Food", "Travel", "Study", "Entertainment", "Other"]

    def __init__(self, amount, category, date, note=""):
        clean_cat = category.strip().title()
        if clean_cat not in self.VALID_CATEGORIES:
            clean_cat = "Other"
        super().__init__(amount, clean_cat, date, note)

    # Polymorphism: Overriding get_summary() with spend-tier classification
    def get_summary(self):
        tier = "High" if self.get_amount() >= 1000 else "Regular"
        return f"[{self.date}] {self.category:<13} | ₹{self.get_amount():>7.2f} | {tier:<7} | {self.note}"

    def to_row(self):
        return [self.date, self.category, self.get_amount(), self.note]


# =====================================================================
# EL ACTIVITY 3: PROBLEM DECOMPOSITION (Isolated Functional Modules)
# =====================================================================
def initialize_sample_data():
    """Creates sample records matching Milestone 1 slides if CSV does not exist."""
    if not os.path.exists(DATA_FILE):
        sample_records = [
            StudentExpense(2400, "Food", "2026-11-05", "Hostel canteen & mess snacks"),
            StudentExpense(1250, "Travel", "2026-11-10", "Metro & auto commute"),
            StudentExpense(1100, "Study", "2026-11-14", "Lab manual & printouts"),
            StudentExpense(890, "Entertainment", "2026-11-18", "Weekend movie & outing"),
            StudentExpense(600, "Other", "2026-11-22", "Toiletries & laundry"),
        ]
        save_all_expenses(sample_records)


def load_expenses():
    """Loads all StudentExpense objects from CSV storage."""
    expenses = []
    if not os.path.exists(DATA_FILE):
        return expenses
    with open(DATA_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)  # Skip header
        for row in reader:
            if len(row) >= 3:
                note = row[3] if len(row) > 3 else ""
                expenses.append(StudentExpense(float(row[2]), row[1], row[0], note))
    return expenses


def save_all_expenses(expenses):
    """Persists list of StudentExpense objects to CSV."""
    with open(DATA_FILE, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Note"])
        for exp in expenses:
            writer.writerow(exp.to_row())


def add_expense(expenses):
    """Module 1: Expense Entry with validation."""
    try:
        amount = float(input("Enter amount (₹): "))
        print("Categories:", ", ".join(StudentExpense.VALID_CATEGORIES))
        category = input("Enter category: ")
        date_str = input("Enter date (YYYY-MM-DD) [Leave blank for today]: ").strip()
        if not date_str:
            date_str = datetime.now().strftime("%Y-%m-%d")
        else:
            datetime.strptime(date_str, "%Y-%m-%d")  # Validate date format
        note = input("Enter optional note: ")

        new_exp = StudentExpense(amount, category, date_str, note)
        expenses.append(new_exp)
        save_all_expenses(expenses)
        print("Expense recorded successfully!")
    except ValueError as e:
        print(f"Invalid input: {e}")


def view_expenses(expenses):
    """Displays all recorded transactions."""
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\n--- ALL RECORDED EXPENSES ---")
    for idx, exp in enumerate(expenses, start=1):
        print(f"{idx}. {exp.get_summary()}")


def delete_expense(expenses):
    """Deletes an expense entry by index."""
    view_expenses(expenses)
    if not expenses:
        return
    try:
        choice = int(input("Enter entry number to delete: "))
        if 1 <= choice <= len(expenses):
            removed = expenses.pop(choice - 1)
            save_all_expenses(expenses)
            print(f"Deleted: {removed.get_summary()}")
        else:
            print("Invalid entry number.")
    except ValueError:
        print("Please enter a valid number.")


# =====================================================================
# EL ACTIVITY 5: DECISION TREE DESIGN (Nested Conditionals & Alerts)
# =====================================================================
def evaluate_budget_status(total_spent, monthly_budget, days_left):
    """Nested decision tree for budget health and daily safe-to-spend."""
    utilization = (total_spent / monthly_budget) * 100 if monthly_budget > 0 else 100
    remaining = monthly_budget - total_spent

    if total_spent > monthly_budget:
        status = "CRITICAL: Budget Exceeded!"
        advice = f"Over budget by ₹{abs(remaining):.2f}. Freeze non-essential spending."
        safe_daily = 0.0
    else:
        safe_daily = remaining / max(days_left, 1)
        if utilization >= 85:
            status = "WARNING: High Utilization (>=85%)"
            if days_left > 5:
                advice = "High risk of overspending before month-end. Limit Food/Entertainment."
            else:
                advice = "Tight margin for final days—stick strictly to daily safe limit."
        elif utilization >= 60:
            status = "MODERATE: Watch Discretionary Spend (60%-84%)"
            advice = "On track, keep daily expenses within safe-to-spend target."
        else:
            status = "HEALTHY: Well Within Budget (<60%)"
            advice = "Great discipline! Surplus can be carried into savings."

    return utilization, remaining, safe_daily, status, advice


# =====================================================================
# EL ACTIVITY 4 & 7: CARD SORTING (Dict Aggregation) & DATA INSIGHTS
# =====================================================================
def generate_analytics_report(expenses, monthly_budget, days_left):
    """Aggregates category totals using hash-map (dict) in O(n) time and prints insights."""
    if not expenses:
        print("No data available for analytics.")
        return

    # O(n) Dictionary aggregation (justified in Activity 4)
    category_totals = {cat: 0.0 for cat in StudentExpense.VALID_CATEGORIES}
    for exp in expenses:
        category_totals[exp.category] = category_totals.get(exp.category, 0.0) + exp.get_amount()

    total_spent = sum(category_totals.values())
    sorted_cats = sorted(category_totals.items(), key=lambda x: x[1], reverse=True)
    top_category, top_amount = sorted_cats[0]

    utilization, remaining, safe_daily, status, advice = evaluate_budget_status(
        total_spent, monthly_budget, days_left
    )

    print("\n" + "=" * 58)
    print("         STUDENT EXPENSE ANALYTICS & INSIGHTS")
    print("=" * 58)
    print(f"Monthly Budget       : ₹{monthly_budget:.2f}")
    print(f"Total Spent          : ₹{total_spent:.2f} ({utilization:.1f}%)")
    print(f"Remaining Balance    : ₹{remaining:.2f}")
    print(f"Days Left in Month   : {days_left}")
    print(f"Daily Safe-to-Spend  : ₹{safe_daily:.2f} / day")
    print(f"Budget Status        : {status}")
    print(f"Actionable Advice    : {advice}")
    print("-" * 58)
    print(f"{'Category':<15} | {'Spent (₹)':>10} | {'Share (%)':>9} | Visual Bar")
    print("-" * 58)

    for cat, amt in sorted_cats:
        pct = (amt / total_spent * 100) if total_spent > 0 else 0
        bar = "█" * int(pct // 4)
        print(f"{cat:<15} | {amt:>10.2f} | {pct:>8.1f}% | {bar}")

    print("-" * 58)
    print(f"KEY INSIGHT: Highest spending is in '{top_category}' (₹{top_amount:.2f}).")
    print("=" * 58)


# =====================================================================
# MAIN MENU LOOP
# =====================================================================
def main():
    initialize_sample_data()
    expenses = load_expenses()
    monthly_budget = 8000.0
    days_left = 10

    while True:
        print("\n=== STUDENT EXPENSE TRACKER (MILESTONE 2) ===")
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. Delete an Expense")
        print("4. Set Monthly Budget & Days Left")
        print("5. View Analytics, Decision Tree Status & Insights")
        print("6. Exit")

        choice = input("Select an option (1-6): ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            delete_expense(expenses)
        elif choice == "4":
            try:
                monthly_budget = float(input("Enter monthly budget (₹): "))
                days_left = int(input("Enter days remaining in month: "))
                print("Budget settings updated!")
            except ValueError:
                print("Invalid numeric input.")
        elif choice == "5":
            generate_analytics_report(expenses, monthly_budget, days_left)
        elif choice == "6":
            print("Saved to expenses.csv. Exiting...")
            break
        else:
            print("Invalid choice. Enter 1-6.")


if __name__ == "__main__":
    main()
