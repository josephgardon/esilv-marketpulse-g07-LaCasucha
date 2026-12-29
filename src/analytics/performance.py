"""Calculs de base : rendements, base 100 et comparaison avec l'indice.

Toutes les fonctions prennent le tableau aligné :
une ligne par date et une colonne par série.
"""

import pandas as pd


def choisir_periode(prix, nb_mois):
    """Garde seulement les derniers mois (1, 3, 6 ou 12)."""
    premiere_date = prix.index[-1] - pd.DateOffset(months=nb_mois)
    return prix[prix.index >= premiere_date]


def rendements_journaliers(prix):
    """Rendement de chaque jour : P(t) / P(t-1) - 1.

    Le premier jour n'a pas de veille, donc pas de rendement : on l'enlève.
    """
    rendements = prix / prix.shift(1) - 1
    return rendements.iloc[1:]


def base_100(prix):
    """Divise chaque série par son premier prix : elles commencent toutes à 100."""
    return prix / prix.iloc[0] * 100


def performance_cumulee(prix):
    """Gain ou perte depuis la première date : P(t) / P(0) - 1."""
    return prix / prix.iloc[0] - 1


def ecart_avec_indice(prix, indice):
    """Performance de chaque action moins celle de l'indice (0,05 = 5 points)."""
    performance = performance_cumulee(prix)
    actions = performance.drop(columns=indice)
    # axis=0 : on enlève la colonne de l'indice à chaque colonne, date par date
    return actions.sub(performance[indice], axis=0)


def ratio_avec_indice(prix, indice):
    """Action divisée par l'indice, en base 100 : au-dessus de 100, l'action fait mieux."""
    prix_100 = base_100(prix)
    actions = prix_100.drop(columns=indice)
    return actions.div(prix_100[indice], axis=0) * 100
