class Expense:

    def __init__(self, expense_id, title, amount, paid_by, category):
        self.expense_id = expense_id
        self.title = title
        self.amount = amount 
        self.paid_by = paid_by
        self.category = category
    

    def show_expense(self):
        print(f"Expense ID:{self.expense_id}, Title:{self.title}, Amount:{self.amount}, Paid by: {self.paid_by.name}, Type of Expense: {self.category}")


exp1 = Expense(2109, "Electric-Bill", 500, ani,"Bills")
exp2 = Expense(9, "Laundry-Bill", 200, ani2, "Bills")
exp3 = Expense(21, "Gym-Bill", 900, ani3, "Lifestyle")
exp4 = Expense(19, "Cosmetics", 1200, ani, "Lifestyle")

exp1.show_expense()
exp2.show_expense()
exp3.show_expense()
exp4.show_expense()

