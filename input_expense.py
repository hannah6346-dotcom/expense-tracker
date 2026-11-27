import csv
import os

FILE_NAME = "expenses.csv"

def add_expense(date, amount, category, notes=""):
    file_exists = os.path.isfile(FILE_NAME)
    with open(FILE_NAME, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["date", "amount", "category", "notes"])
        writer.writerow([date, float(amount), category, notes])
    print(f"已新增：{date} | {category} | ${amount} | {notes}")

if __name__ == "__main__":
    while True:
        date = input("輸入日期 (例如 2026-11-27，直接按 Enter 結束): ").strip()
        if not date:
            break
        amount = input("輸入金額: ").strip()
        category = input("輸入類別 (例如 Food, Transport, Entertainment): ").strip()
        notes = input("輸入備註 (選填): ").strip()
        add_expense(date, amount, category, notes)