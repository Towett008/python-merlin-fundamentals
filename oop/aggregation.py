# one object contains another - but both exist independently
# one to many : One department has many employees
class Department:
    def __init__(self, name):
        self.name = name
        self.employees = [] # direct assosiation

    def add_employee(self, employee):
            self.employees.append(employee)
class Employee:
     def __init__(self, name):
          self.name = name
e1 = Employee("Cynthia")
e2 = Employee("Towett")

it_department = Department("11")
it_department.add_employee(e1)
it_department.add_employee(e2)

print([emp.name for emp in it_department.employees])