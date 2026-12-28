"""Petites données écrites à la main, partagées par les tests. Aucun accès à internet."""

import pandas as pd
import pytest

from src import config

A, B, INDICE = config.SYMBOLES


@pytest.fixture
def prix_alignes():
    """Trois séries alignées, avec des résultats faciles à vérifier à la main."""
    dates = pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08"])
    return pd.DataFrame(
        {
            A: [50.0, 55.0, 44.0, 60.0],
            B: [20.0, 20.0, 22.0, 19.0],
            INDICE: [8000.0, 8080.0, 7920.0, 8400.0],
        },
        index=dates,
    )


@pytest.fixture
def prix_bruts():
    """Lignes de prix où A n'a pas de cours le 7 janvier et B pas le 6 janvier."""
    lignes = [
        ("2026-01-05", A, 50.0),
        ("2026-01-06", A, 55.0),
        ("2026-01-08", A, 60.0),
        ("2026-01-05", B, 20.0),
        ("2026-01-07", B, 22.0),
        ("2026-01-08", B, 19.0),
        ("2026-01-05", INDICE, 8000.0),
        ("2026-01-06", INDICE, 8080.0),
        ("2026-01-07", INDICE, 7920.0),
        ("2026-01-08", INDICE, 8400.0),
    ]
    prix = pd.DataFrame(lignes, columns=["date", "symbole", "cloture"])
    prix["date"] = pd.to_datetime(prix["date"])
    prix["cloture_ajustee"] = prix["cloture"]
    return prix
