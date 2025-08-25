class Transaction:
    def __init__(self,trans,amount,category,notes):
        self.trans=trans
        self.amount=amount
        self.category=category
        self.notes=notes
    
    def __str__(self):
        return f"Transaction Type: {self.trans}, Amount: {self.amount}, Category: {self.category}, Notes: {self.notes}"

class BudgetTracker:
    def __init__(self,file_name="transactions.txt"):
        self.file_name = file_name
        self.transactions = []
        self.load_transactions()
    
    def add_transaction(self):
        trans = input("Enter transaction type (income/expense): ").strip().lower()
        amount = float(input("Enter amount: "))
        category = input("Enter category: ").strip()
        notes = input("Enter notes: ").strip()

        self.transactions.append(Transaction(trans, amount, category, notes))
        self.save_transactions()
        print("Transaction added successfully.")

    def view_transactions(self):
        if not self.transactions:
            print("No transactions found.")
            return
        
        for t in self.transactions:
            print(t)

    def filter_transactions(self):
        filter_type = input("Enter type(Income/Expense): ").strip().lower()
        filter_category = input(f"Enter category: ").strip().lower()
        found = False

        for t in self.transactions:
            if (filter_type and t.trans.lower() != filter_type):
                continue
            if (filter_category and t.category.lower() != filter_category):
                continue
            print(t)
            found = True
        if not found:
            print("No matching transactions found.")

    def view_summary(self):
        total_income = sum(t.amount for t in self.transactions if t.trans.lower() == 'income')
        total_expense = sum(t.amount for t in self.transactions if t.trans.lower() == 'expense')
        balance = total_income - total_expense
        print(f"Total Income: ₹{total_income}")
        print(f"Total Expense: ₹{total_expense}")
        print(f"Balance: ₹{balance}")

    def save_transactions(self):
        with open(self.file_name, 'w') as f:
            for t in self.transactions:
                f.write(f"{t.trans},{t.amount},{t.category},{t.notes}\n")
    

    def load_transactions(self):
        try:
            with open(self.file_name, 'r') as f:
                for line in f:
                    parts = line.strip().split(',')
                    if len(parts) == 4:
                        trans, amount, category, notes = parts
                        self.transactions.append(Transaction(trans, float(amount), category, notes))
        except FileNotFoundError:
            pass
       

def main():
    tracker = BudgetTracker()
    while True:
        print("\nBudget Tracker Menu:")
        print("1. Add Transaction")
        print("2. View All Transactions")
        print("3. Filter Transactions")
        print("4. View Summary")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == '1':
            tracker.add_transaction()
        elif choice == '2':
            tracker.view_transactions()
        elif choice == '3':
            tracker.filter_transactions()
        elif choice == '4':
            tracker.view_summary()
        elif choice == '5':
            print("Exiting Budget Tracker.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()