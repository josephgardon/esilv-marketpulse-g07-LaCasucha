"""Les paramètres doivent respecter le sujet."""

import pandas as pd

from src import config


def test_trois_series_differentes_sans_apple():
    assert len(set(config.SYMBOLES)) == 3
    assert "AAPL" not in config.SYMBOLES


def test_periode_d_environ_un_an():
    jours = (pd.Timestamp(config.DATE_FIN) - pd.Timestamp(config.DATE_DEBUT)).days
    assert 360 <= jours <= 370


def test_chaque_serie_a_un_nom():
    # Le dashboard affiche config.NOMS[symbole] : il faut un nom pour chaque série
    for symbole in config.SYMBOLES:
        assert symbole in config.NOMS
