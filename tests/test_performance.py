"""Rendements, base 100 et comparaison, vérifiés avec des calculs faits à la main."""

import pandas as pd
import pytest

from src import config
from src.analytics.performance import (
    base_100,
    choisir_periode,
    ecart_avec_indice,
    performance_cumulee,
    ratio_avec_indice,
    rendements_journaliers,
)

A, B, INDICE = config.SYMBOLES


def test_la_base_100_commence_a_100(prix_alignes):
    resultat = base_100(prix_alignes)
    assert resultat.iloc[0].tolist() == [100, 100, 100]
    # A : 50 -> 55 -> 44 -> 60, donc 100 -> 110 -> 88 -> 120
    assert resultat[A].tolist() == pytest.approx([100, 110, 88, 120])


def test_rendements_journaliers(prix_alignes):
    rendements = rendements_journaliers(prix_alignes)
    assert len(rendements) == 3  # 4 dates donnent 3 rendements
    assert rendements[A].tolist() == pytest.approx([0.10, -0.20, 60 / 44 - 1])


def test_les_rendements_composes_donnent_la_performance(prix_alignes):
    # (1 + r1) x (1 + r2) x (1 + r3) - 1 doit égaler P(fin) / P(début) - 1
    composes = (1 + rendements_journaliers(prix_alignes)).prod() - 1
    directe = performance_cumulee(prix_alignes).iloc[-1]
    assert composes.tolist() == pytest.approx(directe.tolist())


def test_ecart_avec_l_indice(prix_alignes):
    ecart = ecart_avec_indice(prix_alignes, INDICE)
    assert list(ecart.columns) == [A, B]
    # A : +20 %, B : -5 %, indice : +5 %
    assert ecart.iloc[-1].tolist() == pytest.approx([0.15, -0.10])


def test_ratio_avec_l_indice(prix_alignes):
    ratio = ratio_avec_indice(prix_alignes, INDICE)
    assert ratio.iloc[0].tolist() == pytest.approx([100, 100])
    assert ratio[A].iloc[-1] == pytest.approx(120 / 105 * 100)


def test_une_periode_plus_courte_recommence_a_100():
    dates = pd.date_range("2026-01-01", "2026-06-30")
    prix = pd.DataFrame({A: range(1, len(dates) + 1)}, index=dates)
    un_mois = choisir_periode(prix, 1)
    assert un_mois.index[0] == pd.Timestamp("2026-05-30")
    assert base_100(un_mois).iloc[0, 0] == 100
