"""Télécharge les trois séries et enregistre une copie dans le dépôt.

Lancer depuis le dossier du projet : python -m scripts.fetch_data
"""

from src import config
from src.data.errors import ErreurDonnees
from src.data.loader import enregistrer_copie
from src.data.quality import aligner_prix, nettoyer_prix, rapport_qualite
from src.data.yahoo import telecharger_prix

if __name__ == "__main__":
    try:
        prix = telecharger_prix(config.SYMBOLES, config.DATE_DEBUT, config.DATE_FIN)
        propres = nettoyer_prix(prix)
        alignes = aligner_prix(propres, config.SYMBOLES, "cloture")
    except ErreurDonnees as erreur:
        print(f"ERREUR : {erreur}")
        raise SystemExit(1) from None

    enregistrer_copie(prix)
    print(rapport_qualite(prix, propres, config.SYMBOLES).to_string(index=False))
    print(f"{len(alignes)} dates communes. Copie écrite dans {config.FICHIER_COPIE}")
