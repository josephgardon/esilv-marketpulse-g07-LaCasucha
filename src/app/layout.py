"""La structure de la page et les petits blocs d'affichage."""

import pandas as pd
from dash import dcc, html

from src import config
from src.app.figures import METRIQUES

PERIODES = {1: "1 mois", 3: "3 mois", 6: "6 mois", 12: "1 an"}
TYPES_DE_COURS = {
    "cloture": "Hors dividendes",
    "cloture_ajustee": "Dividendes réinvestis",
}
SOURCES = {
    "yahoo": "Yahoo Finance (direct)",
    "copie": "Copie Yahoo enregistrée",
    "exemple": "Exemple fictif (hors ligne)",
}


def nombre_fr(valeur, decimales=1, signe=False):
    """Écrit un nombre à la française : 12.34 devient "12,3"."""
    if pd.isna(valeur):
        return "n.d."
    if signe:
        texte = f"{valeur:+.{decimales}f}"
    else:
        texte = f"{valeur:.{decimales}f}"
    # virgule à la place du point, et vrai signe moins
    return texte.replace(".", ",").replace("-", "\u2212")


def pourcentage(valeur, signe=False):
    """Écrit 0.123 sous la forme "12,3 %"."""
    return nombre_fr(valeur * 100, signe=signe) + " %"


def menu(identifiant, titre, choix, valeur):
    """Un menu déroulant avec son titre au-dessus."""
    options = [{"label": texte, "value": code} for code, texte in choix.items()]
    return html.Div(
        [
            html.Label(titre, htmlFor=identifiant),
            dcc.Dropdown(options, valeur, id=identifiant, clearable=False),
        ],
        className="control",
    )


def page(source_par_defaut):
    """Construit la page. Les blocs vides sont remplis par le callback."""
    return html.Main(
        [
            html.H1("MarketPulse"),
            html.P(
                "BNP Paribas et Société Générale font-elles mieux que le CAC 40 ?",
                className="lead",
            ),
            html.Div(
                [
                    menu("periode", "Période", PERIODES, 12),
                    menu("metrique", "Métrique", METRIQUES, "base100"),
                    menu("colonne", "Cours utilisé", TYPES_DE_COURS, "cloture"),
                    menu("source", "Source", SOURCES, source_par_defaut),
                ],
                className="controls",
            ),
            dcc.Loading(
                [
                    html.Div(id="bandeau"),
                    html.P(id="texte-periode", className="period"),
                    html.Div(id="cartes", className="cards"),
                    dcc.Graph(id="graphique", config={"displaylogo": False}),
                ]
            ),
            html.Details([html.Summary("Qualité des données"), html.Div(id="qualite")]),
            html.P(
                "Le CAC 40 suivi ici est un indice de prix : il ne compte pas les dividendes. "
                "Le choix « Dividendes réinvestis » avantage donc les actions face à l'indice. "
                "Projet étudiant, pas un conseil en investissement.",
                className="note",
            ),
        ]
    )


def bandeau(message, alerte):
    """Bandeau qui dit d'où viennent les données (en jaune si alerte)."""
    if alerte:
        return html.Div(message, className="banner warning")
    return html.Div(message, className="banner")


def carte(symbole, chiffres):
    """La carte d'une série, avec sa performance en gros."""
    if symbole == config.INDICE:
        role = "Indice de référence"
        ecart = "référence"
        correlation = "référence"
    else:
        role = "Action"
        ecart = nombre_fr(chiffres["ecart"] * 100, signe=True) + " pts"
        correlation = nombre_fr(chiffres["correlation"], 2)

    lignes = [
        ("Écart avec l'indice", ecart),
        ("Volatilité annualisée", pourcentage(chiffres["volatilite"])),
        ("Baisse maximale", pourcentage(chiffres["baisse_max"])),
        ("Corrélation avec l'indice", correlation),
    ]
    details = []
    for titre, valeur in lignes:
        details.append(html.Dt(titre))
        details.append(html.Dd(valeur))

    return html.Div(
        [
            html.Div(f"{role} · {symbole}", className="card-role"),
            html.H2(config.NOMS[symbole]),
            html.Div(pourcentage(chiffres["performance"], signe=True), className="card-value"),
            html.Div("performance sur la période", className="card-role"),
            html.Dl(details),
        ],
        className="card",
    )


def tableau_qualite(rapport, nb_dates_communes):
    """Tableau des cours valides, rejetés et manquants pour chaque série."""
    titres = ["Série", "Cours valides", "Lignes rejetées", "Dates manquantes", "Début", "Fin"]
    lignes = []
    for _, ligne in rapport.iterrows():
        cellules = [
            config.NOMS[ligne["symbole"]],
            ligne["valides"],
            ligne["rejetes"],
            ligne["manquantes"],
            ligne["debut"].strftime("%d/%m/%Y"),
            ligne["fin"].strftime("%d/%m/%Y"),
        ]
        lignes.append(html.Tr([html.Td(c) for c in cellules]))

    return html.Div(
        [
            html.Table([html.Thead(html.Tr([html.Th(t) for t in titres])), html.Tbody(lignes)]),
            html.P(
                f"{nb_dates_communes} dates communes sur toute la période. Quand une série n'a "
                "pas de cours à une date, cette date est retirée des trois ; aucun cours n'est "
                "inventé."
            ),
        ]
    )
