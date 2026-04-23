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
