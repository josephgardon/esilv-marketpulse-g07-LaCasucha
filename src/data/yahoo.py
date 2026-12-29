"""Téléchargement des cours sur Yahoo Finance."""

import pandas as pd
import yfinance as yf

from src.data.errors import ErreurDonnees


def telecharger_prix(symboles, date_debut, date_fin):
    """Télécharge les cours quotidiens des symboles entre deux dates incluses."""
    # Yahoo s'arrête la veille de la date de fin, donc on ajoute un jour
    fin = pd.Timestamp(date_fin) + pd.Timedelta(days=1)

    try:
        brut = yf.download(
            symboles,
            start=date_debut,
            end=fin.strftime("%Y-%m-%d"),
            auto_adjust=False,  # pour avoir le cours normal ET le cours ajusté
            progress=False,
        )
    except Exception as erreur:
        raise ErreurDonnees(f"Yahoo Finance est injoignable : {erreur}") from erreur

    if brut is None or brut.empty:
        raise ErreurDonnees("Yahoo Finance n'a renvoyé aucune donnée.")

    return mettre_en_forme(brut, symboles)


def mettre_en_forme(brut, symboles):
    """Transforme le tableau de yfinance en un tableau simple.

    yfinance renvoie une colonne par (type de prix, symbole).
    On veut une ligne par date et par symbole, avec 4 colonnes :
    date, symbole, cloture, cloture_ajustee.
    """
    morceaux = []
    for symbole in symboles:
        # Quand un symbole échoue, yfinance laisse une colonne vide
        if ("Close", symbole) not in brut.columns or brut[("Close", symbole)].isna().all():
            raise ErreurDonnees(f"Aucune donnée reçue pour {symbole}.")

        morceau = pd.DataFrame()
        morceau["date"] = pd.to_datetime(brut.index).tz_localize(None).normalize()
        morceau["symbole"] = symbole
        morceau["cloture"] = brut[("Close", symbole)].to_numpy()
        morceau["cloture_ajustee"] = brut[("Adj Close", symbole)].to_numpy()
        morceaux.append(morceau)

    return pd.concat(morceaux, ignore_index=True)
