"""Mise en forme des données Yahoo, testée avec un faux tableau (sans internet)."""

import pandas as pd
import pytest
import yfinance

from src import config
from src.data.errors import ErreurDonnees
from src.data.yahoo import mettre_en_forme, telecharger_prix


@pytest.fixture
def tableau_yahoo():
    """Un tableau qui a la même forme que celui renvoyé par yfinance."""
    dates = pd.to_datetime(["2026-01-05", "2026-01-06"])
    colonnes = pd.MultiIndex.from_product([["Close", "Adj Close"], config.SYMBOLES])
    valeurs = [[50, 20, 8000, 48, 19, 8000], [55, 21, 8080, 53, 20, 8080]]
    return pd.DataFrame(valeurs, index=dates, columns=colonnes, dtype=float)


def test_une_ligne_par_date_et_par_symbole(tableau_yahoo):
    prix = mettre_en_forme(tableau_yahoo, config.SYMBOLES)
    assert list(prix.columns) == ["date", "symbole", "cloture", "cloture_ajustee"]
    assert len(prix) == 6
    premiere = prix.iloc[0]
    assert premiere["symbole"] == config.ACTION_A
    assert premiere["cloture"] == 50
    assert premiere["cloture_ajustee"] == 48


def test_symbole_absent(tableau_yahoo):
    with pytest.raises(ErreurDonnees, match="INCONNU"):
        mettre_en_forme(tableau_yahoo, ["INCONNU"])


def test_colonne_vide(tableau_yahoo):
    tableau_yahoo[("Close", config.ACTION_B)] = None
    with pytest.raises(ErreurDonnees, match=config.ACTION_B):
        mettre_en_forme(tableau_yahoo, config.SYMBOLES)


def test_la_date_de_fin_est_incluse(tableau_yahoo, monkeypatch):
    # On remplace le vrai téléchargement par une fausse fonction qui note ce qu'on lui demande
    demande = {}

    def faux_download(symboles, **options):
        demande.update(options)
        return tableau_yahoo

    monkeypatch.setattr(yfinance, "download", faux_download)
    telecharger_prix(config.SYMBOLES, "2026-01-05", "2026-01-06")
    assert demande["end"] == "2026-01-07"


def test_reponse_vide(monkeypatch):
    monkeypatch.setattr(yfinance, "download", lambda *args, **kwargs: pd.DataFrame())
    with pytest.raises(ErreurDonnees, match="aucune donnée"):
        telecharger_prix(config.SYMBOLES, "2026-01-05", "2026-01-06")


def test_pas_de_reseau(monkeypatch):
    def download_en_panne(*args, **kwargs):
        raise ConnectionError("pas de réseau")

    monkeypatch.setattr(yfinance, "download", download_en_panne)
    with pytest.raises(ErreurDonnees, match="injoignable"):
        telecharger_prix(config.SYMBOLES, "2026-01-05", "2026-01-06")
