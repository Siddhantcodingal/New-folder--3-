class Employee:
    def __init__(self,name,score):
        self.name=name
        self.score=score
    def display(self,rank):
        print(f"Rank:{rank}-{self.name}:{self.score}")
class Performance_Manager:
    def __init__(self,employees):
        self.employees=employees
    def show_ranking(self):
        sorted_employees=sorted(self.employees,key=lambda e:e.score,reverse=True)
        print("\nEmployee performance ranking\n")
        for index,emp in enumerate(sorted_employees,start=1):
            emp.display(index)
e1=Employee("Jack",90)
e2=Employee("John",80)
e3=Employee("Sam",95)
e4=Employee("Mike",75)
n1=Performance_Manager([e1,e2,e3,e4])
n1.show_ranking()
        


