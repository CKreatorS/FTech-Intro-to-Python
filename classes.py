class Employee:

    def __init__ (self, ID, name, age, title):
        self.ID = ID
        self.name = name
        self.age = age
        self.title = title

        def printName(self):
            print(f"Employee Name: {self.name}")

emp1 = Employee(1, "John Doe", 30, "Software Engineer")
print(emp1.name)