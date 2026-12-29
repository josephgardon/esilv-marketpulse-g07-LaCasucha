"""Le dashboard se construit et se met à jour sans internet."""

import pytest

from src import config
from src.app import main
from src.app.figures import METRIQUES, graphique
from src.app.layout import nombre_fr, pourcentage
from src.data.errors import ErreurDonnees


def test_l_application_se_cree():
    assert main.app.layout is not None
    assert len(main.app.callback_map) == 1


@pytest.mark.parametrize("metrique", METRIQUES)
def test_chaque_metrique_se_trace(prix_alignes, metrique):
    noms = [courbe.name for courbe in graphique(prix_alignes, metrique).data]
    assert "BNP Paribas" in noms
    assert "Société Générale" in noms
    # l'écart et le ratio n'ont pas de courbe pour l'indice
    if metrique in ("ecart", "ratio"):
        assert len(noms) == 2
    else:
        assert len(noms) == 3


@pytest.mark.parametrize("nb_mois", [1, 3, 6, 12])
@pytest.mark.parametrize("colonne", ["cloture", "cloture_ajustee"])
def test_mise_a_jour_avec_l_exemple(nb_mois, colonne):
    bandeau, periode, cartes, figure, qualite = main.mettre_a_jour(
        nb_mois, "base100", colonne, "exemple"
    )
    assert "FICTIVES" in bandeau.children
    assert "séances communes" in periode
    assert len(cartes) == 3
    assert len(figure.data) == 3
    for courbe in figure.data:
        assert courbe.y[0] == pytest.approx(100)


def test_message_si_pas_de_donnees(monkeypatch):
    def panne(source):
        raise ErreurDonnees("Yahoo Finance est injoignable.")

    monkeypatch.setattr(main, "charger_prix", panne)
    bandeau, _, cartes, figure, _ = main.mettre_a_jour(12, "base100", "cloture", "yahoo")
    assert "Données indisponibles" in bandeau.children
    assert cartes == []
    assert len(figure.data) == 0


def test_format_francais():
    assert nombre_fr(1.25, 2) == "1,25"
    assert pourcentage(-0.034, signe=True) == "\u22123,4 %"
    assert nombre_fr(float("nan")) == "n.d."
    assert config.NOMS[config.INDICE] == "CAC 40"
