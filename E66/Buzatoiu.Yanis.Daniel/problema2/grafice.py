"""Citește CSV-ul și generează cele trei grafice cerute."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from date_student import X, Y

FOLDER = Path(__file__).resolve().parent
CSV_FILE = FOLDER / "data.csv"
OUTPUT = FOLDER / "grafice_generate"

COLOANE = ["Durata", "Puls", "MaxPuls", "Calorii"]
FISIERE_GRAFICE = (
    "grafic_1_toate.png",
    "grafic_2_primele_X.png",
    "grafic_3_ultimele_Y.png",
)


def citeste_date():
    date = pd.read_csv(CSV_FILE)
    if not set(COLOANE).issubset(date.columns):
        raise ValueError("CSV-ul trebuie să conțină Durata, Puls, MaxPuls și Calorii.")
    # Numerotăm înregistrările de la 1 și păstrăm celulele lipsă ca NaN.
    date.index = date.index + 1
    return date


def pregateste_axa(ax, titlu):
    ax.set_title(titlu)
    ax.set_xlabel("Numărul înregistrării")
    ax.set_ylabel("Valoarea")
    ax.grid(alpha=0.3)
    ax.legend()


def traseaza_grafice(date, figuri):
    """Construiește aceleași grafice pentru afișarea standard și pentru interfața web."""
    ax_toate, ax_primele, ax_ultimele = [figura.subplots() for figura in figuri]

    date[COLOANE].plot(ax=ax_toate, linewidth=1.5)
    pregateste_axa(ax_toate, "Toate valorile din CSV")

    date.head(X)[["Durata", "Puls", "Calorii"]].plot(ax=ax_primele, marker="o")
    pregateste_axa(ax_primele, f"Primele {X} valori")

    ultimele = date.tail(Y)
    # Pentru E66, X % 6 == 5: verde și albastru, cu marker diamant.
    ax_ultimele.plot(
        ultimele.index, ultimele["Durata"], color="green", marker="D", label="Durata"
    )
    ax_ultimele.plot(
        ultimele.index, ultimele["Puls"], color="blue", marker="D", label="Puls"
    )
    pregateste_axa(ax_ultimele, f"Ultimele {Y} valori (X % 6 = {X % 6})")
    ax_ultimele.set_xticks(ultimele.index)


def creeaza_grafice(afiseaza=True):
    date = citeste_date()
    OUTPUT.mkdir(exist_ok=True)
    figuri = [plt.figure(figsize=(10, 5), layout="constrained") for _ in FISIERE_GRAFICE]

    try:
        traseaza_grafice(date, figuri)
        for figura, nume_fisier in zip(figuri, FISIERE_GRAFICE):
            figura.savefig(OUTPUT / nume_fisier, dpi=170)

        print(f"Înregistrări citite: {len(date)}")
        print(f"Valori lipsă la Calorii: {date['Calorii'].isna().sum()}")
        print(f"Grafice salvate în: {OUTPUT}")
        if afiseaza:
            plt.show()
    finally:
        for figura in figuri:
            plt.close(figura)


def main():
    parser = argparse.ArgumentParser(description="Afișează graficele din data.csv.")
    parser.add_argument("--no-show", action="store_true", help="Salvează graficele ca PNG.")
    argumente = parser.parse_args()
    if argumente.no_show:
        plt.switch_backend("Agg")
    creeaza_grafice(afiseaza=not argumente.no_show)


if __name__ == "__main__":
    main()
