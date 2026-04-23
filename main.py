class Person:

    def __init__(self, person_id, name):
        self.person_id = person_id
        self.name = name 
    

    def person_details(self):
        print(f"ID:{self.person_id}, Name: {self.name}")


ani = Person(2109, "Aniket")
ani2 = Person(921, "Ritesh")
ani3 = Person(21, "Rupali")
ani.person_details()



#         -------- Second Class -------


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





#      New Class ------Expense Manager-------


class ExpenseManager:

    def __init__(self):
        self.people_list = []
        self.expense_list = []

        
    
    def add_person(self, person):
        self.people_list.append(person)
       
    
    def add_expense(self, expense):
        self.expense_list.append(expense)
    

    def show_people(self):
        for x in self.people_list:
            x.person_details()
    

    def show_exp(self):
        for x in self.expense_list:
            x.show_expense()
    

    def find_by_category(self, category):
        for x in self.expense_list:
            if x.category==category:
                x.show_expense()


    def total_spent(self):
        total = 0
        for x in self.expense_list:
            total = total+x.amount
        print(f" Total amount spent as of right now: {total}")
    

    def spent_by_person(self, person_name):
        total = 0
        for x in self.expense_list:
            if x.paid_by.name == person_name:
                total+=x.amount
        print(f"Name: {person_name} Paid in total: {total}")
    

    def highest_exp(self):
        highest = self.expense_list[0]

        for x in self.expense_list:
            if x.amount>highest.amount:
                highest = x
        
    

    def lowest_exp(self):
        lowest = self.expense_list[0]

        for x in self.expense_list:
            if x.amount<lowest.amount:
                lowest = x 
        
        lowest.show_expense()
    

    def count_expenses(self):
        total_count = 0

        for x in self.expense_list:
            total_count+=1
        print(f"Total Expenses count is : {total_count}")
    

    def avg_amount(self):
       
       total = 0
       count = 0

       for x in self.expense_list:
           total+=x.amount
           count+=1
        
       avg =  total/count
       print(f"Average Exp: {avg}")
    

    def find_exp_id(self, expense_id):
        for x in self.expense_list:
            if x.expense_id==expense_id:
                x.show_expense()
    


    def delete_exp_id(self, expense_id):
        for x in self.expense_list:
            if x.expense_id==expense_id:
                self.expense_list.remove(x)
                print("Expenses deleted")
                break








       


       
        
        


man1 = ExpenseManager()

man1.add_person(ani)
man1.add_person(ani2)
man1.add_person(ani2)
man1.add_person(ani3)


man1.add_expense(exp1)
man1.add_expense(exp2)
man1.add_expense(exp3)
man1.add_expense(exp4)

man1.find_by_category("Lifestyle")

man1.total_spent()



man1.spent_by_person("Aniket")
man1.spent_by_person("Ritesh")

man1.highest_exp()

man1.lowest_exp()

man1.count_expenses()

man1.avg_amount()

man1.find_exp_id(9)

