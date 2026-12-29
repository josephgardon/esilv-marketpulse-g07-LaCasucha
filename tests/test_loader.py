"""La source affichée doit toujours être la vraie source."""

import pytest

from src import config
from src.data import loader
from src.data.errors import ErreurDonnees


@pytest.fixture(autouse=True)
def dossier_temporaire(tmp_path, monkeypatch):
    """Chaque test écrit sa copie dans un dossier temporaire et repart sans téléchargement."""
    monkeypatch.setattr(config, "FICHIER_COPIE", tmp_path / "prix.csv")
    monkeypatch.setattr(config, "FICHIER_DATE_COPIE", tmp_path / "date.txt")
    monkeypatch.setattr(loader, "telechargement", None)


@pytest.fixture
def yahoo_en_panne(monkeypatch):
    def panne(*args):
        raise ErreurDonnees("Yahoo Finance est injoignable")

    monkeypatch.setattr(loader, "telecharger_prix", panne)


def test_l_exemple_est_annonce_comme_fictif():
    prix, message, alerte = loader.charger_prix(loader.EXEMPLE)
    assert alerte
    assert "FICTIVES" in message
    assert set(prix["symbole"]) == set(config.SYMBOLES)


def test_yahoo_n_est_appele_qu_une_fois(prix_bruts, monkeypatch):
    appels = []

    def faux_telechargement(*args):
        appels.append(args)
        return prix_bruts

    monkeypatch.setattr(loader, "telecharger_prix", faux_telechargement)
    loader.charger_prix(loader.YAHOO)
    loader.charger_prix(loader.YAHOO)
    assert len(appels) == 1


def test_copie_relue_avec_sa_date(prix_bruts):
    loader.enregistrer_copie(prix_bruts)
    prix, message, alerte = loader.charger_prix(loader.COPIE)
    assert len(prix) == len(prix_bruts)
    assert "enregistrée le" in message
    assert not alerte


def test_yahoo_en_panne_utilise_la_copie_et_le_dit(yahoo_en_panne, prix_bruts):
    loader.enregistrer_copie(prix_bruts)
    prix, message, alerte = loader.charger_prix(loader.YAHOO)
    assert alerte
    assert "indisponible" in message
    assert len(prix) == len(prix_bruts)


def test_yahoo_en_panne_sans_copie_ne_prend_jamais_l_exemple(yahoo_en_panne):
    with pytest.raises(ErreurDonnees, match="injoignable"):
        loader.charger_prix(loader.YAHOO)
