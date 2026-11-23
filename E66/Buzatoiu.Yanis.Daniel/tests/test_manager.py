from problema1.employee import Employee
from problema1.main import main
from problema1.manager import Manager


def test_manager_mosteneste_employee_si_retine_argumentele():
    taskuri = {"test": "New"}
    manager = Manager("Ion", 6000, taskuri, "Team Lead", "E66_Buzatoiu")
    assert isinstance(manager, Employee)
    assert manager.name == "Ion"
    assert manager.salary == 6000
    assert manager.tasks == taskuri
    assert manager.tasks is not taskuri
    assert manager.position == "Team Lead"
    assert manager.department == "E66_Buzatoiu"


def test_mgr_count_creste():
    initial = Manager.mgr_count
    Manager("Ana", 6500, {}, "QA", "E66_Buzatoiu")
    assert Manager.mgr_count == initial + 1


def test_display_employee_afiseaza_numai_valori(capsys):
    manager = Manager(
        "Ana", 6000, {"raport": "New", "cod": "Completed"}, "Lead", "E66_Buzatoiu"
    )
    manager.display_employee()
    assert capsys.readouterr().out == "['New', 'Completed']\n"


def test_emp_count_este_vizibil_in_ambele_clase():
    initial = Employee.empCount
    angajat = Employee("Ion", 4000)
    manager = Manager("Ana", 6000, {}, "Dev", "E66_Buzatoiu")
    assert angajat.emp_count == manager.emp_count == Employee.empCount == initial + 2


def test_display_emp_count_foloseste_contorul_corect(capsys):
    angajat = Employee("Ion", 4000)
    angajat.display_emp_count()
    assert capsys.readouterr().out == f"Total number of employee(s) is {angajat.emp_count}\n"


def test_rularea_individuala_e66(capsys):
    main()
    rezultat = capsys.readouterr().out
    assert "X = 11, Y = 8, X % 6 = 5" in rezultat
    assert "Manageri creați: 1" in rezultat
    assert "Taskuri pentru fiecare manager: 1" in rezultat
    assert "Name: Angajat 1, Salary: 4000" in rezultat
    assert "\n['New']\n" in rezultat
    assert "Departament: E66_Buzatoiu" in rezultat
