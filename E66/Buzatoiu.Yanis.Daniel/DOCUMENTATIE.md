---
title: "Tema de parcurs Python"
subtitle: "Buzațoiu Yanis Daniel · E66 · Proiect individual"
lang: ro
---

## 1. Instalare și rulare

Sunt necesare Python 3.10 sau mai nou și acces la un terminal. Deschide terminalul în `Buzatoiu.Yanis.Daniel`, directorul cu `requirements.txt`. Lasă `data.csv` în `problema2/`. Pandas citește datele, Matplotlib trasează graficele, Flask oferă interfața web, iar pytest rulează testele.

```bash
python -m pip install -r requirements.txt
python -m problema1.main
python -m problema2.grafice
python -m pytest -q
```

Problema 2 salvează trei fișiere PNG în `problema2/grafice_generate/` și deschide ferestrele Matplotlib. Pentru rulare fără ferestre, folosește `python -m problema2.grafice --no-show`.

Interfața web pornește cu `python -m flask --app problema2.interfata run`. Deschide [pagina locală](http://127.0.0.1:5000/) în browser. Ctrl+C oprește serverul.

## 2. Personalizarea individuală E66

În `date_student.py`, liniile 3–9, sunt centralizate prenumele, numele și echipa. `X` se obține adunând lungimile prenumelor `Yanis` și `Daniel`, deci `X = 5 + 6 = 11`. `Y = 8` este lungimea numelui `Buzațoiu`. Spațiile dintre prenume sunt excluse prin păstrarea prenumelor separat. Litera `ț` ocupă un singur caracter, iar cratima ar fi inclusă în lungimea unui nume compus.

`X % 6 = 5` stabilește ce afișează managerul și stilul celui de-al treilea grafic. Departamentul este `E66_Buzatoiu`, cu prefixul E66 și un singur nume de familie. În departament și în numele directorului am păstrat forma fără diacritice din arhiva inițială.

În exemplul de la problema 1, `Angajat 1`, `Manager 1`, salariile, poziția `Team Lead` și taskurile sunt valori demonstrative. Personalizarea cerută vine din numele studentului și din echipă.

**Convenția de calcul.** Pentru `Y = 8`, împărțirile din enunț dau 1,6 manageri și aproximativ 1,33 taskuri. Enunțul nu precizează rotunjirea. Am păstrat împărțirea întreagă din proiect, `Y // 5 = 1` și `Y // 6 = 1`. Rezultă un manager cu un task.

## 3. Problema 1 · Employee și Manager

- **`problema1/employee.py`, liniile 4–24.** `empCount` este contorul comun din clasa de bază. Constructorul îl incrementează, inclusiv când este apelat prin `super()` de un manager, iar `__del__` îl decrementează la distrugerea obiectului. Proprietatea `emp_count` expune valoarea sub numele folosit în enunț. `display_emp_count()` folosește această proprietate. În fișierul profesorului, metoda încerca să citească `Employee.emp_count`, care era nedefinit. Exemplul global din fișierul de pornire este înlocuit de exemplul explicit din `main()`, astfel încât importul modulului să nu afecteze contorul.
- **`problema1/manager.py`, liniile 4–18.** `Manager` moștenește `Employee`. Constructorul primește `name, salary, task, position, department`. `super()` inițializează partea de angajat. `dict(task)` creează o copie a dicționarului cu denumiri de taskuri și stări. `mgr_count` crește la fiecare manager construit și păstrează totalul cumulativ. Suprascrierea `display_employee()` afișează lista de stări, conform cazului 5.
- **`problema1/main.py`, liniile 7–46.** `"_".join(...)` combină prefixul echipei cu numele studentului. Programul creează un `Employee` și un `Manager`, apelează `display_employee()` pentru fiecare și citește `emp_count` de pe ambele instanțe. În rularea de sine stătătoare, cele două citiri afișează valoarea 2, deoarece ambele obiecte folosesc același contor. `mgr_count` afișează 1.

## 4. Problema 2 · Grafice din CSV

Fișierul inclus are 169 de înregistrări. Valorile au fost comparate rând cu rând cu `data.pdf`, inclusiv cele cinci valori lipsă la `Calorii`, din înregistrările 18, 28, 92, 119 și 142. Pandas le tratează ca `NaN`, iar graficul păstrează întreruperile corespunzătoare.

În `problema2/grafice.py`, `citeste_date()` (linia 23) construiește un `DataFrame` și numerotează rândurile de la 1. `traseaza_grafice()` (linia 40) desenează:

1. Toate înregistrările, cu `Durata`, `Puls`, `MaxPuls` și `Calorii`.
2. Înregistrările 1–11, cu `Durata`, `Puls` și `Calorii`. Selecția se face cu `head(X)`.
3. Înregistrările 162–169, cu `Durata` în verde și `Puls` în albastru. Selecția se face cu `tail(Y)`, iar `marker="D"` pune un diamant pe fiecare valoare.

Pe axa orizontală apare numărul înregistrării. Pe axa verticală apar valorile numerice ale seriilor. Unitățile diferă între coloane, iar legenda identifică fiecare serie. `creeaza_grafice()` (linia 62) salvează PNG-urile și folosește `plt.show()` pentru afișare.

## 5. Bonusuri și predare

| Cerință | Stare |
| --- | --- |
| Teste pentru problema 1 | Șase teste pytest pentru constructor și moștenire, cele două contoare, afișarea valorilor și rularea E66. |
| Interfață pentru problema 2 | Flask servește cele trei grafice pe o pagină locală. Ruta `/` din `problema2/interfata.py` reutilizează funcția de trasare. Două teste suplimentare verifică datele graficelor și răspunsul paginii. |
| Git și GitHub | Repository [github.com/yanisbuzatoiu/tema-python-e66](https://github.com/yanisbuzatoiu/tema-python-e66). Soluțiile sunt în [ramura individuală E66-Buzatoiu-Yanis-Daniel](https://github.com/yanisbuzatoiu/tema-python-e66/tree/E66-Buzatoiu-Yanis-Daniel), în directorul studentului. |
| Referințe suplimentare | Secțiunea 6 indică sursele și aplicarea lor în cod. README-ul repository-ului prezintă exemplele propuse cadrului didactic. |

Pentru predare, directorul `Buzatoiu.Yanis.Daniel` se așază în `Shared/rezolvare.tema.de.parcurs/<grupa>/E66/`, în grupa confirmată pe platforma cursului. Subdirectoarele `problema1` și `problema2` conțin sursele ambelor probleme.

## 6. Referințe bibliografice

- **Materialele cursului.** `Tema1.v0.3.pdf` pentru formule, coloane și stiluri. `employee.py` pentru clasa de bază. `data.pdf` pentru verificarea CSV-ului.
- **Python.** Moștenirea și suprascrierea metodelor din `Manager`. [Classes](https://docs.python.org/3/tutorial/classes.html#inheritance)
- **Pandas.** Încărcarea unui fișier CSV și interpretarea celulelor goale. [pandas.read_csv](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)
- **Matplotlib.** Tabelul de markeri identifică diamantul. Exemplul Flask arată cum se salvează o figură ca PNG în memorie cu `BytesIO`. Pagina E66 încorporează astfel cele trei grafice din CSV. [Markers](https://matplotlib.org/stable/api/markers_api.html) · [Embed in a web application server](https://matplotlib.org/stable/gallery/user_interfaces/web_application_server_sgskip.html)
- **Flask.** Clientul de test cere ruta `/` din pytest. În proiect, testul verifică răspunsul HTTP 200 și cele trei imagini din pagină. [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/) · [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/)
- **pytest.** Exemplul cu `capsys.readouterr().out` permite verificarea exactă a afișării. La problema 1, testul dă managerului două taskuri și verifică lista celor două stări în ordinea lor. [Capturing stdout and stderr](https://docs.pytest.org/en/stable/how-to/capture-stdout-stderr.html)
- **ChatGPT.** Asistență la verificarea proiectului și structurarea testelor. [Sinteza discuției de lucru și deciziile verificabile în cod](https://github.com/yanisbuzatoiu/tema-python-e66/blob/E66-Buzatoiu-Yanis-Daniel/ASISTENTA_AI.md)
