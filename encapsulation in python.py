class Employee:
    def __init__(self,name,salary):
        self.name = name       # public
        self._salary = salary  # private

    class show_salary(self):
            print("Salary:",self._salary)

emp = Employee("Robert",60000)
print(emp.name)      # public accessible
emp.show_salary()    # Accessing private correctiy
# print(emp,_salary) #Error: Not accessible dirctly
