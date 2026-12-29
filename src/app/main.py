"""Lancement du dashboard : python -m src.app.main"""

import os

from dash import Dash, Input, Output

from src import config
from src.analytics.kpi import calculer_kpi
from src.analytics.performance import choisir_periode
from src.app.figures import graphique, graphique_vide
from src.app.layout import bandeau, carte, page, tableau_qualite
from src.data.errors import ErreurDonnees
from src.data.loader import charger_prix
from src.data.quality import aligner_prix, nettoyer_prix, rapport_qualite

# Source choisie au démarrage (yahoo par défaut, voir scripts/run.sh)
SOURCE = os.getenv("MARKETPULSE_SOURCE", "yahoo")

app = Dash(__name__, title="MarketPulse")
app.layout = page(SOURCE)


@app.callback(
    Output("bandeau", "children"),
    Output("texte-periode", "children"),
    Output("cartes", "children"),
    Output("graphique", "figure"),
    Output("qualite", "children"),
    Input("periode", "value"),
    Input("metrique", "value"),
    Input("colonne", "value"),
    Input("source", "value"),
)
def mettre_a_jour(nb_mois, metrique, colonne, source):
    """Appelée à chaque changement d'un menu : recalcule et réaffiche tout."""
    # 1. Charger, nettoyer et aligner les données
    try:
        prix_bruts, message, alerte = charger_prix(source)
        prix_propres = nettoyer_prix(prix_bruts)
        prix_alignes = aligner_prix(prix_propres, config.SYMBOLES, colonne)
    except ErreurDonnees as erreur:
        # Pas de données : on affiche un message clair au lieu de planter
        texte = f"Données indisponibles. {erreur} Choisissez une autre source."
        return bandeau(texte, True), "", [], graphique_vide("Aucune donnée à afficher"), ""

    # 2. Garder la période choisie et calculer les chiffres clés
    prix = choisir_periode(prix_alignes, nb_mois)
    chiffres = calculer_kpi(prix, config.INDICE)

    # 3. Construire ce qui est affiché
    debut = prix.index[0].strftime("%d/%m/%Y")
    fin = prix.index[-1].strftime("%d/%m/%Y")
    texte_periode = f"Du {debut} au {fin} · données quotidiennes · {len(prix)} séances communes"
    cartes = [carte(symbole, chiffres.loc[symbole]) for symbole in config.SYMBOLES]
    rapport = rapport_qualite(prix_bruts, prix_propres, config.SYMBOLES)

    return (
        bandeau(message, alerte),
        texte_periode,
        cartes,
        graphique(prix, metrique),
        tableau_qualite(rapport, len(prix_alignes)),
    )


if __name__ == "__main__":
    app.run(host=os.getenv("HOST", "127.0.0.1"), port=int(os.getenv("PORT", "8050")))
