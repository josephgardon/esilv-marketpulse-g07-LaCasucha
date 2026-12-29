"""Crée les données d'exemple FICTIVES, utilisées sans internet et dans les tests.

Lancer depuis le dossier du projet : python -m scripts.make_sample
"""

import numpy as np
import pandas as pd

from src import config


def creer_exemple():
    """Simule trois séries qui bougent ensemble, avec un peu de hasard propre à chacune."""
    # On fixe le hasard pour obtenir toujours le même fichier
    hasard = np.random.default_rng(42)

    # Jours de semaine de la période, sans quelques jours fériés
    feries = ["2025-12-25", "2025-12-26", "2026-01-01", "2026-04-03", "2026-04-06", "2026-05-01"]
    dates = pd.bdate_range(config.DATE_DEBUT, config.DATE_FIN)
    dates = dates.difference(pd.to_datetime(feries))

    # Le mouvement commun à tout le marché, chaque jour
    marche = hasard.normal(0.0003, 0.008, len(dates))

    # Pour chaque série : premier prix, sensibilité au marché, risque propre, dividende
    parametres = {
        config.ACTION_A: (100.0, 1.2, 0.009, 5.0),
        config.ACTION_B: (100.0, 1.4, 0.012, 3.0),
        config.INDICE: (1000.0, 1.0, 0.0, 0.0),
    }
    date_dividende = pd.Timestamp("2026-05-20")

    morceaux = []
    for symbole, (premier_prix, sensibilite, risque_propre, dividende) in parametres.items():
        rendements = sensibilite * marche + hasard.normal(0, risque_propre, len(dates))
        rendements[0] = 0  # le premier jour vaut exactement le premier prix
        cloture = pd.Series(premier_prix * np.cumprod(1 + rendements), index=dates)

        # Le cours ajusté baisse les prix d'avant le dividende, comme sur Yahoo
        prix_veille = cloture[cloture.index < date_dividende].iloc[-1]
        facteur = 1 - dividende / prix_veille
        ajustee = cloture.where(cloture.index >= date_dividende, cloture * facteur)

        morceau = pd.DataFrame()
        morceau["date"] = dates
        morceau["symbole"] = symbole
        morceau["cloture"] = cloture.round(4).to_numpy()
        morceau["cloture_ajustee"] = ajustee.round(4).to_numpy()
        morceaux.append(morceau)

    exemple = pd.concat(morceaux, ignore_index=True)

    # Deux trous exprès, pour montrer comment les dates manquantes sont gérées
    trou_a = (exemple["symbole"] == config.ACTION_A) & (exemple["date"] == "2026-02-10")
    trou_b = (exemple["symbole"] == config.ACTION_B) & (exemple["date"] == "2026-07-15")
    return exemple[~(trou_a | trou_b)]


if __name__ == "__main__":
    config.FICHIER_EXEMPLE.parent.mkdir(parents=True, exist_ok=True)
    creer_exemple().to_csv(config.FICHIER_EXEMPLE, index=False)
    print(f"Exemple fictif écrit dans {config.FICHIER_EXEMPLE}")
