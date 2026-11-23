from .employee import Employee


class Manager(Employee):
    """Un Manager este si un Employee si are o pozitie si un departament."""

    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.tasks = dict(task)
        self.position = position
        self.department = department
        Manager.mgr_count += 1

    def display_employee(self):
        # X = 11, X % 6 = 5: afisam numai valorile dictionarului tasks.
        print(list(self.tasks.values()))
