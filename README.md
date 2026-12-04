# Tema de parcurs Python · E66

Buzațoiu Yanis Daniel · proiect individual. Soluțiile sunt în directorul studentului, pe [ramura E66-Buzatoiu-Yanis-Daniel](https://github.com/yanisbuzatoiu/tema-python-e66/tree/E66-Buzatoiu-Yanis-Daniel).

| Componentă | Unde se verifică |
| --- | --- |
| Problema 1 · Employee și Manager | [Codul sursă](E66/Buzatoiu.Yanis.Daniel/problema1/) și [cele șase teste pytest](E66/Buzatoiu.Yanis.Daniel/tests/test_manager.py) |
| Problema 2 · Date și grafice | [Citirea CSV-ului și trasarea graficelor](E66/Buzatoiu.Yanis.Daniel/problema2/grafice.py), [interfața Flask](E66/Buzatoiu.Yanis.Daniel/problema2/interfata.py) și [testele graficelor și ale paginii](E66/Buzatoiu.Yanis.Daniel/tests/test_grafice.py) |
| Documentație | [Calculele pentru E66, explicațiile pe fișiere și bibliografia](E66/Buzatoiu.Yanis.Daniel/DOCUMENTATIE.md) |

## Rulare

Din rădăcina repository-ului, instalează pachetele și rulează testele cu Python 3.10 sau mai nou.

```bash
python -m pip install -r E66/Buzatoiu.Yanis.Daniel/requirements.txt
python -m pytest -q
```

Pentru a deschide interfața web, pornește serverul din directorul studentului.

```bash
cd E66/Buzatoiu.Yanis.Daniel
python -m flask --app problema2.interfata run
```

Pagina afișează graficul tuturor celor 169 de înregistrări, graficul primelor 11 și graficul ultimelor 8. [Deschide pagina pe calculatorul pe care rulează Flask](http://127.0.0.1:5000/).

## Referințe propuse cadrului didactic

- La problema 1, exemplul cu `capsys.readouterr().out` arată cum se poate testa textul trimis la consolă. Testul pentru `Manager.display_employee()` folosește această metodă pentru a verifica exact lista stărilor taskurilor. [pytest · Capturing stdout and stderr](https://docs.pytest.org/en/stable/how-to/capture-stdout-stderr.html)
- La problema 2, exemplul oficial Matplotlib arată cum se randează o figură în memorie și cum se include imaginea în răspunsul Flask. Aceeași tehnică permite paginii E66 să afișeze cele trei grafice generate din CSV la deschidere. [Matplotlib · Embed in a web application server](https://matplotlib.org/stable/gallery/user_interfaces/web_application_server_sgskip.html)
- Pentru verificarea interfeței, clientul de test Flask poate cere ruta `/` direct din pytest. Testul din proiect verifică răspunsul HTTP și prezența celor trei imagini PNG. [Flask · Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/)
