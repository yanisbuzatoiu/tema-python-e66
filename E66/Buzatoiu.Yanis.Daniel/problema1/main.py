from date_student import TEAM_ID, TEAM_SURNAMES, X, Y

from .employee import Employee
from .manager import Manager

# Împărțirea întreagă dă un manager și un task per manager pentru Y = 8.
NR_MANAGERI = Y // 5
TASKURI_MANAGER = Y // 6


def main():
    department = "_".join([TEAM_ID] + TEAM_SURNAMES)

    angajat = Employee("Angajat 1", 4000)
    angajat.modify_task("Raport", "In progress")

    manageri = []
    for i in range(NR_MANAGERI):
        taskuri = {}
        for j in range(TASKURI_MANAGER):
            taskuri[f"task_{j + 1}"] = "New" if j % 2 == 0 else "Completed"
        manager = Manager(
            name=f"Manager {i + 1}",
            salary=6000 + i * 500,
            task=taskuri,
            position="Team Lead",
            department=department,
        )
        manageri.append(manager)

    print(f"X = {X}, Y = {Y}, X % 6 = {X % 6}")
    print(f"Manageri creați: {NR_MANAGERI}")
    print(f"Taskuri pentru fiecare manager: {TASKURI_MANAGER}")
    print("\n--- Employee ---")
    angajat.display_employee()

    print("\n--- Manager ---")
    for manager in manageri:
        manager.display_employee()

    print("\n--- Atributul emp_count ---")
    print("Employee:", angajat.emp_count)
    if manageri:
        print("Manager:", manageri[0].emp_count)
    print("Număr total de obiecte Manager create:", Manager.mgr_count)
    print("Departament:", department)


if __name__ == "__main__":
    main()
