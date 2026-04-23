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
