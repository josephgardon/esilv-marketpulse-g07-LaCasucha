"""Chiffres clés affichés dans les cartes du dashboard."""

import math

import pandas as pd

from src.analytics.performance import (
    ecart_avec_indice,
    performance_cumulee,
    rendements_journaliers,
)
from src.config import JOURS_PAR_AN


def volatilite_annualisee(prix):
    """Écart-type des rendements journaliers, ramené à un an avec racine de 252."""
    return rendements_journaliers(prix).std() * math.sqrt(JOURS_PAR_AN)


def baisse_maximale(prix):
    """Pire baisse depuis un plus haut. C'est un nombre négatif (ou 0)."""
    plus_haut = prix.cummax()  # le plus haut prix atteint jusqu'à chaque date
    baisse = prix / plus_haut - 1
    return baisse.min()


def calculer_kpi(prix, indice):
    """Fait un tableau avec une ligne par série et une colonne par chiffre clé."""
    kpi = pd.DataFrame()
    kpi["performance"] = performance_cumulee(prix).iloc[-1]
    kpi["ecart"] = ecart_avec_indice(prix, indice).iloc[-1]  # vide pour l'indice
    kpi["volatilite"] = volatilite_annualisee(prix)
    kpi["baisse_max"] = baisse_maximale(prix)
    kpi["correlation"] = rendements_journaliers(prix).corr()[indice]
    return kpi
