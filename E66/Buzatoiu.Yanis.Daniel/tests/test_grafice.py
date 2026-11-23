from base64 import b64decode
from re import findall

from matplotlib.figure import Figure

from problema2.grafice import citeste_date, traseaza_grafice
from problema2.interfata import app


def test_grafice_e66_folosesc_selectiile_si_stilul_din_enunt():
    date = citeste_date()
    assert len(date) == 169
    assert list(date.index[date["Calorii"].isna()]) == [18, 28, 92, 119, 142]

    figuri = [Figure(), Figure(), Figure()]
    traseaza_grafice(date, figuri)
    toate, primele, ultimele = [figura.axes[0].lines for figura in figuri]

    assert [linie.get_label() for linie in toate] == ["Durata", "Puls", "MaxPuls", "Calorii"]
    assert [linie.get_label() for linie in primele] == ["Durata", "Puls", "Calorii"]
    assert [linie.get_label() for linie in ultimele] == ["Durata", "Puls"]

    for linii, inregistrari in ((toate, range(1, 170)), (primele, range(1, 12)),
                               (ultimele, range(162, 170))):
        assert all(list(linie.get_xdata()) == list(inregistrari) for linie in linii)

    assert [(linie.get_color(), linie.get_marker()) for linie in ultimele] == [
        ("green", "D"), ("blue", "D")
    ]


def test_interfata_web_afiseaza_toate_graficele():
    raspuns = app.test_client().get("/")
    assert raspuns.status_code == 200
    html = raspuns.get_data(as_text=True)
    assert "Tema E66 · 169 de înregistrări" in html
    imagini = findall(r'src="data:image/png;base64,([^"]+)"', html)
    assert len(imagini) == 3
    assert all(b64decode(imagine).startswith(b"\x89PNG\r\n\x1a\n") for imagine in imagini)
