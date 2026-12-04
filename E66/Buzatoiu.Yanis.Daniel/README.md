# Tema Python E66

Proiect individual — Buzațoiu Yanis Daniel.

## Instalare și rulare

Deschide un terminal în directorul `Buzatoiu.Yanis.Daniel`, unde se află `requirements.txt`. Ai nevoie de Python 3.10 sau mai nou.

```bash
python -m pip install -r requirements.txt
python -m problema1.main
python -m problema2.grafice
```

Poți genera cele trei grafice în format PNG și pe un calculator fără interfață grafică. Fișierele se salvează în `problema2/grafice_generate/`.

```bash
python -m problema2.grafice --no-show
```

Pentru interfața web și testele automate:

```bash
python -m flask --app problema2.interfata run
```

Deschide [interfața locală](http://127.0.0.1:5000/) în browser. Oprește serverul cu Ctrl+C. După oprire sau din alt terminal deschis în același director, poți rula testele:

```bash
python -m pytest -q
```

În `DOCUMENTATIE.pdf` și `DOCUMENTATIE.docx` găsești personalizarea E66, explicațiile pentru ambele probleme și referințele. Pentru predare, directorul studentului se așază în `Shared/rezolvare.tema.de.parcurs/<grupa>/E66/`. Codul real al grupei se preia din platforma cursului.

## Ramura Git

`Istoric_E66.bundle` se află lângă folderul `E66` din arhivă. Din directorul în care ai extras arhiva, poți reconstrui ramura locală:

```bash
git clone -b E66-Buzatoiu-Yanis-Daniel Istoric_E66.bundle proiect-E66-git
```

Codul și istoricul proiectului pot fi consultate pe GitHub. [Repository](https://github.com/yanisbuzatoiu/tema-python-e66) · [Ramura E66-Buzatoiu-Yanis-Daniel](https://github.com/yanisbuzatoiu/tema-python-e66/tree/E66-Buzatoiu-Yanis-Daniel)
