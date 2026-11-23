class Employee:
    """Clasa de bază din fișierul oferit de profesor."""

    empCount = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {}
        Employee.empCount += 1

    @property
    def emp_count(self):
        # Expune denumirea din enunț și păstrează contorul din fișierul inițial.
        return Employee.empCount

    def display_emp_count(self):
        print(f"Total number of employee(s) is {self.emp_count}")

    def display_employee(self):
        print(f"Name: {self.name}, Salary: {self.salary}")

    def __del__(self):
        Employee.empCount -= 1

    def update_salary(self, new_salary):
        self.salary = new_salary

    def modify_task(self, task_name, status="New"):
        self.tasks[task_name] = status

    def display_task(self, status):
        print(f"Taskuri cu statusul {status}")
        for name in self.tasks:
            if self.tasks[name] == status:
                print(name)
