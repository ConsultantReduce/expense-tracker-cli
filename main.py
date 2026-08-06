import json
from pathlib import Path

DATA_FILE = Path("data/expenses.json")


def load_expenses():
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_expenses(items):
    DATA_FILE.parent.mkdir(exist_ok=True)
    DATA_FILE.write_text(
        json.dumps(items, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def add_expense(amount: float, note: str):
    items = load_expenses()
    items.append({"amount": amount, "note": note})
    save_expenses(items)
    print(f"Added: {amount} - {note}")


def list_expenses():
    items = load_expenses()
    if not items:
        print("No expenses yet.")
        return

    total = 0.0
    for i, item in enumerate(items, 1):
        print(f"{i}. {item['amount']} - {item['note']}")
        total += item["amount"]
    print(f"Total: {total}")


def main():
    print("1) Add expense  2) List expenses")
    choice = input("> ").strip()

    if choice == "1":
        amount = float(input("Amount: "))
        note = input("Note: ")
        add_expense(amount, note)
    elif choice == "2":
        list_expenses()
    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()
