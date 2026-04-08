class employee:
    def __init__(self,name,salary):
        self._name = name
        self._salary = salary
emp = employee("madhumitha",50000)
print(emp._salary)

class Manager(employee):
    def show_salary(self):
        print(f"salary:{self._salary}")

mgr = Manager("madhumitha",80000)
mgr.show_salary()
        