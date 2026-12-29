"""Chiffres clés : volatilité, baisse maximale et tableau complet."""

import math
import statistics

import pytest

from src import config
from src.analytics.kpi import baisse_maximale, calculer_kpi, volatilite_annualisee

A, B, INDICE = config.SYMBOLES


def test_volatilite(prix_alignes):
    rendements_a = [0.10, -0.20, 60 / 44 - 1]
    attendu = statistics.stdev(rendements_a) * math.sqrt(252)
    assert volatilite_annualisee(prix_alignes)[A] == pytest.approx(attendu)


def test_baisse_maximale(prix_alignes):
    baisse = baisse_maximale(prix_alignes)
    assert baisse[A] == pytest.approx(44 / 55 - 1)  # de 55 à 44
    assert baisse[B] == pytest.approx(19 / 22 - 1)  # de 22 à 19


def test_tableau_des_chiffres_cles(prix_alignes):
    kpi = calculer_kpi(prix_alignes, INDICE)
    assert list(kpi.index) == [A, B, INDICE]
    assert kpi["performance"].tolist() == pytest.approx([0.20, -0.05, 0.05])
    assert kpi.loc[A, "ecart"] == pytest.approx(0.15)
    assert math.isnan(kpi.loc[INDICE, "ecart"])  # pas d'écart de l'indice avec lui-même
    assert kpi.loc[INDICE, "correlation"] == pytest.approx(1)
