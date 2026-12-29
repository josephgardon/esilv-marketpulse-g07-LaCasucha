"""Le graphique qui compare les trois séries."""

import plotly.graph_objects as go

from src import config
from src.analytics.performance import (
    base_100,
    ecart_avec_indice,
    performance_cumulee,
    ratio_avec_indice,
    rendements_journaliers,
)

# Les métriques du menu : code utilisé dans le programme -> titre affiché
METRIQUES = {
    "base100": "Cours en base 100",
    "performance": "Performance cumulée (%)",
    "rendements": "Rendements quotidiens (%)",
    "ecart": "Écart de performance avec l'indice (points)",
    "ratio": "Ratio action / indice (base 100)",
}

# Chaque série garde toujours la même couleur
COULEURS = {
    config.ACTION_A: "#257de0",
    config.ACTION_B: "#f47230",
    config.INDICE: "#4a4a4a",
}


def calculer_metrique(prix, metrique):
    """Calcule les valeurs à tracer. Les pourcentages sont multipliés par 100."""
    if metrique == "base100":
        return base_100(prix)
    if metrique == "performance":
        return performance_cumulee(prix) * 100
    if metrique == "rendements":
        return rendements_journaliers(prix) * 100
    if metrique == "ecart":
        return ecart_avec_indice(prix, config.INDICE) * 100
    if metrique == "ratio":
        return ratio_avec_indice(prix, config.INDICE)
    raise ValueError(f"Métrique inconnue : {metrique}")


def graphique(prix, metrique):
    """Trace une courbe par série."""
    valeurs = calculer_metrique(prix, metrique)
    figure = go.Figure()

    for symbole in valeurs.columns:
        style = {"color": COULEURS[symbole], "width": 2}
        if symbole == config.INDICE:
            style["dash"] = "dot"  # l'indice est en pointillés
        figure.add_scatter(
            x=valeurs.index,
            y=valeurs[symbole],
            name=config.NOMS[symbole],
            mode="lines",
            line=style,
            hovertemplate="%{y:.2f}",
        )

    # Ligne grise de référence : 100 pour les bases 100, 0 pour le reste
    if metrique in ("base100", "ratio"):
        reference = 100
    else:
        reference = 0
    figure.add_hline(y=reference, line_color="#b5b5b5", line_width=1)

    figure.update_layout(
        template="plotly_white",
        height=430,
        hovermode="x unified",  # une seule bulle avec les trois valeurs
        separators=", ",  # virgule pour les décimales, à la française
        margin={"l": 60, "r": 20, "t": 40, "b": 40},
        legend={"orientation": "h", "y": 1.12, "x": 0},
        yaxis_title=METRIQUES[metrique],
    )
    figure.update_xaxes(showgrid=False, tickformat="%d/%m/%y", hoverformat="%d/%m/%Y")
    figure.update_yaxes(gridcolor="#ececec", zeroline=False)
    return figure


def graphique_vide(message):
    """Zone de graphique avec seulement un message, quand il n'y a rien à tracer."""
    figure = go.Figure()
    figure.add_annotation(text=message, showarrow=False, font={"size": 16, "color": "#666666"})
    figure.update_layout(template="plotly_white", height=430)
    figure.update_xaxes(visible=False)
    figure.update_yaxes(visible=False)
    return figure
