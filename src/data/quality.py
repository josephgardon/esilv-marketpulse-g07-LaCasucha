"""Nettoyage des cours et alignement des trois séries sur les mêmes dates."""

import pandas as pd

from src.data.errors import ErreurDonnees

COLONNES = ["date", "symbole", "cloture", "cloture_ajustee"]


def nettoyer_prix(prix):
    """Enlève les lignes inutilisables : prix vide, prix négatif ou nul, date en double.

    On ne remplace jamais un prix manquant par celui de la veille :
    cela créerait de faux rendements de 0 % et ferait baisser la volatilité.
    """
    for colonne in COLONNES:
        if colonne not in prix.columns:
            raise ErreurDonnees(f"Colonne manquante : {colonne}")

    propre = prix.dropna(subset=["cloture", "cloture_ajustee"])
    propre = propre[(propre["cloture"] > 0) & (propre["cloture_ajustee"] > 0)]
    propre = propre.drop_duplicates(subset=["date", "symbole"], keep="last")
    propre = propre.sort_values(["symbole", "date"])
    return propre.reset_index(drop=True)


def rapport_qualite(prix_bruts, prix_propres, symboles):
    """Compte, pour chaque série, les cours valides, rejetés et les dates manquantes."""
    toutes_les_dates = set(prix_propres["date"])
    lignes = []

    for symbole in symboles:
        dates = prix_propres[prix_propres["symbole"] == symbole]["date"]
        nb_lignes_brutes = int((prix_bruts["symbole"] == symbole).sum())
        lignes.append(
            {
                "symbole": symbole,
                "valides": len(dates),
                "rejetes": nb_lignes_brutes - len(dates),
                "manquantes": len(toutes_les_dates - set(dates)),
                "debut": dates.min(),
                "fin": dates.max(),
            }
        )

    return pd.DataFrame(lignes)


def aligner_prix(prix_propres, symboles, colonne):
    """Fait un tableau avec une colonne par série, sur les dates communes aux trois."""
    for symbole in symboles:
        if symbole not in set(prix_propres["symbole"]):
            raise ErreurDonnees(f"Série absente : {symbole}")

    # pivot : une ligne par date, une colonne par symbole
    tableau = prix_propres.pivot(index="date", columns="symbole", values=colonne)
    tableau = tableau[symboles]

    # dropna enlève les dates où il manque le prix d'au moins une série
    tableau = tableau.dropna().sort_index()

    if len(tableau) < 2:
        raise ErreurDonnees("Pas assez de dates communes aux trois séries.")

    tableau.columns.name = None
    return tableau
