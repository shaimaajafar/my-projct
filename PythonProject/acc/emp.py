class Employee:
    def __init__(self):
        self.name = ""

    def input_name(self):
        self.name = input("Enter employee name: ")


class SalaryEmployee(Employee):
    def __init__(self):
        super().__init__()
        self.basic_salary = 0.0
        self.bonus = 0.0

    def input_salary_details(self):
        self.basic_salary = float(input("Enter basic salary: "))
        self.bonus = float(input("Enter bonus amount: "))

    def calculate_total_salary(self):
        return self.basic_salary + self.bonus

    def display_details(self):
        total_salary = self.calculate_total_salary()
        print(f"Employee Name: {self.name}")
        print(f"Total Salary: {total_salary}")



emp = SalaryEmployee()
emp.input_name()
emp.input_salary_details()
emp.display_details()
