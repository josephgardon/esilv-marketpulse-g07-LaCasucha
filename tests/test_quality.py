"""Nettoyage, rapport de qualité et alignement des trois séries."""

import pandas as pd
import pytest

from src import config
from src.data.errors import ErreurDonnees
from src.data.quality import aligner_prix, nettoyer_prix, rapport_qualite

A, B, INDICE = config.SYMBOLES


def test_on_garde_seulement_les_dates_communes(prix_bruts):
    alignes = aligner_prix(prix_bruts, config.SYMBOLES, "cloture")
    # A manque le 7, B manque le 6 : il reste le 5 et le 8
    assert list(alignes.index) == list(pd.to_datetime(["2026-01-05", "2026-01-08"]))
    assert list(alignes.columns) == [A, B, INDICE]
    assert alignes.loc["2026-01-08"].tolist() == [60.0, 19.0, 8400.0]


def test_les_mauvaises_lignes_sont_retirees_et_comptees(prix_bruts):
    mauvais = prix_bruts.copy()
    mauvais.loc[1, "cloture"] = None  # prix vide pour A
    mauvais.loc[4, "cloture"] = -1.0  # prix négatif pour B
    mauvais = pd.concat([mauvais, mauvais.tail(1)], ignore_index=True)  # doublon pour l'indice

    propres = nettoyer_prix(mauvais)
    rapport = rapport_qualite(mauvais, propres, config.SYMBOLES)

    assert rapport["rejetes"].tolist() == [1, 1, 1]
    assert (propres["cloture"] > 0).all()


def test_les_dates_manquantes_sont_comptees(prix_bruts):
    rapport = rapport_qualite(prix_bruts, prix_bruts, config.SYMBOLES)
    assert rapport["manquantes"].tolist() == [1, 1, 0]


def test_serie_absente(prix_bruts):
    sans_b = prix_bruts[prix_bruts["symbole"] != B]
    with pytest.raises(ErreurDonnees, match="absente"):
        aligner_prix(sans_b, config.SYMBOLES, "cloture")


def test_aucune_date_commune(prix_bruts):
    # A ne garde que le 5 janvier : il n'y a plus qu'une date commune
    garder = (prix_bruts["symbole"] != A) | (prix_bruts["date"] == "2026-01-05")
    with pytest.raises(ErreurDonnees, match="dates communes"):
        aligner_prix(prix_bruts[garder], config.SYMBOLES, "cloture")


def test_colonne_manquante(prix_bruts):
    with pytest.raises(ErreurDonnees, match="cloture_ajustee"):
        nettoyer_prix(prix_bruts.drop(columns="cloture_ajustee"))
