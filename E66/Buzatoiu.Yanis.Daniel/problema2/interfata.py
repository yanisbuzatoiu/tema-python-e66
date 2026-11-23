"""Interfața web locală pentru cele trei grafice din problema 2."""

from base64 import b64encode
from io import BytesIO

from flask import Flask, render_template
from matplotlib.figure import Figure

from date_student import TEAM_ID, X, Y
from .grafice import citeste_date, traseaza_grafice

app = Flask(__name__)


@app.get("/")
def grafice():
    date = citeste_date()
    titluri = ("Toate valorile", f"Primele {X} valori", f"Ultimele {Y} valori")
    figuri = [Figure(figsize=(10, 4.8), layout="constrained") for _ in titluri]
    traseaza_grafice(date, figuri)

    imagini = []
    for figura in figuri:
        with BytesIO() as continut:
            figura.savefig(continut, format="png", dpi=125)
            imagini.append(b64encode(continut.getvalue()).decode("ascii"))

    return render_template(
        "grafice.html",
        echipa=TEAM_ID,
        nr_randuri=len(date),
        grafice=list(zip(titluri, imagini)),
    )
