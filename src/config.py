"""Paramètres du projet : les trois séries, la période et les fichiers.

Pour changer d'action ou de période, il suffit de modifier ce fichier.
"""

from pathlib import Path

# Les trois séries comparées, avec leur symbole Yahoo Finance
ACTION_A = "BNP.PA"
ACTION_B = "GLE.PA"
INDICE = "^FCHI"
SYMBOLES = [ACTION_A, ACTION_B, INDICE]

# Les noms affichés dans le dashboard.
# On réutilise les constantes : si on change un symbole, le nom suit tout seul.
NOMS = {
    ACTION_A: "BNP Paribas",
    ACTION_B: "Société Générale",
    INDICE: "CAC 40",
}

# Période fixe d'un an : tout le monde retrouve les mêmes chiffres
DATE_DEBUT = "2025-12-01"
DATE_FIN = "2026-11-30"

# Nombre de jours de bourse dans une année (pour la volatilité annuelle)
JOURS_PAR_AN = 252

# Emplacement des fichiers de données
DOSSIER_PROJET = Path(__file__).parent.parent
FICHIER_EXEMPLE = DOSSIER_PROJET / "data" / "sample" / "sample_prices.csv"
FICHIER_COPIE = DOSSIER_PROJET / "data" / "snapshots" / "yahoo_prices.csv"
FICHIER_DATE_COPIE = DOSSIER_PROJET / "data" / "snapshots" / "date_copie.txt"
