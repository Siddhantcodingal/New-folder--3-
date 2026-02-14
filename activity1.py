class employee:
    def __init__(self,name,designation):
        self.name=name
        self.designation=designation
    def display(self):
        print(f"The name of the employee is {self.name}. Their designation is {self.designation}")
    def __del__(self):
        print(f"{self.name} destroyed")
e1=employee("Sam","Manager")
e2=employee("John","Intern")
e1.display()
e2.display()
        