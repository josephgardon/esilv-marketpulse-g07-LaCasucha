"""Choix de la source des données.

Il y a trois sources possibles :
- "yahoo" : téléchargement direct sur Yahoo Finance
- "copie" : la dernière copie Yahoo enregistrée dans le dépôt
- "exemple" : des données FICTIVES pour travailler sans internet
"""

import pandas as pd

from src import config
from src.data.errors import ErreurDonnees
from src.data.yahoo import telecharger_prix

YAHOO = "yahoo"
COPIE = "copie"
EXEMPLE = "exemple"

# On garde le téléchargement en mémoire pour ne pas rappeler Yahoo à chaque clic
telechargement = None


def lire_csv(chemin):
    """Lit un fichier CSV de prix."""
    if not chemin.exists():
        raise ErreurDonnees(f"Fichier introuvable : {chemin.name}")
    return pd.read_csv(chemin, parse_dates=["date"])


def enregistrer_copie(prix):
    """Enregistre les prix téléchargés et la date du jour."""
    config.FICHIER_COPIE.parent.mkdir(parents=True, exist_ok=True)
    prix.to_csv(config.FICHIER_COPIE, index=False)
    aujourd_hui = pd.Timestamp.now().strftime("%d/%m/%Y")
    config.FICHIER_DATE_COPIE.write_text(aujourd_hui + "\n", encoding="utf-8")


def charger_copie():
    """Renvoie les prix de la copie et un texte qui dit de quand elle date."""
    prix = lire_csv(config.FICHIER_COPIE)
    texte = "copie Yahoo Finance enregistrée"
    if config.FICHIER_DATE_COPIE.exists():
        texte += " le " + config.FICHIER_DATE_COPIE.read_text(encoding="utf-8").strip()
    return prix, texte


def charger_prix(source):
    """Renvoie trois choses : les prix, un message sur leur origine, et une alerte.

    L'alerte vaut True quand l'utilisateur doit faire attention :
    données fictives, ou Yahoo en panne.
    """
    global telechargement

    if source == EXEMPLE:
        prix = lire_csv(config.FICHIER_EXEMPLE)
        message = "DONNÉES D'EXEMPLE FICTIVES : ces prix ne sont pas des prix de marché."
        return prix, message, True

    if source == COPIE:
        prix, texte = charger_copie()
        return prix, f"Source : {texte}.", False

    if source != YAHOO:
        raise ValueError(f"Source inconnue : {source}")

    try:
        if telechargement is None:
            telechargement = telecharger_prix(config.SYMBOLES, config.DATE_DEBUT, config.DATE_FIN)
        return telechargement, "Source : Yahoo Finance, téléchargement direct.", False

    except ErreurDonnees as erreur_yahoo:
        # Yahoo ne répond pas : on prend la copie enregistrée et on le dit.
        # On ne passe jamais tout seul aux données fictives.
        try:
            prix, texte = charger_copie()
        except ErreurDonnees:
            raise erreur_yahoo from None
        return prix, f"Yahoo Finance indisponible. Source : {texte}.", True
