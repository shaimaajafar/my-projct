class Person:
    def __init__(self):
        self.name=""
    def input_name(self):
        self.name=input("enter student's name:")
class Student(Person):
    def __init__(self):
        super().__init__()
        self.mark1=0
        self.mark2=0
        self.total=0
        self.average=0

    def input_mark(self):
     self.mark1=float(input("enter mark1:"))
     self.mark2=float(input("enter mark2:"))
    def calculate_results(self):
        self.total=self.mark1+self.mark2
        self.average=self.total/2
    def display(self):
     print("\n----student report----")
     print(f"name:{self.name}")
     print(f"total marks:{self.total}")
     print(f"average marks:{self.average}")

obj=Student()
obj.input_name()
obj.input_mark()
obj.calculate_results()
obj.display()


