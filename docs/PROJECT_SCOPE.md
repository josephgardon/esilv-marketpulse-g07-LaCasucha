# Cahier des charges MarketPulse

## 1. Équipe La Casucha

| Membre | Compte GitHub | Rôle principal |
|---|---|---|
| Marlon Froissart | @mrlnfroissart | Référent, cahier des charges, calculs financiers, dashboard, version finale |
| Joseph Gardon | @josephgardon | Environnement et CI, acquisition et qualité des données, choix de la source |

- Dépôt : https://github.com/josephgardon/esilv-marketpulse-g07-LaCasucha
- Intervenant : ELANGA NKO’O Steve Patrick Lionel
- Date de rédaction : 28/12/2026
- Validation des instruments par l'intervenant : validés le 28/12/2026 (BNP Paribas et Société Générale face au CAC 40)
- Usage de l'IA : autorisé par l'intervenant

## 2. Question financière

**Sur un an, les deux grandes banques françaises BNP Paribas et Société Générale ont-elles fait mieux que le CAC 40, et avec quel niveau de risque ?**

Les deux entreprises ont le même métier, la même place de cotation et la même devise. Leur écart vient donc surtout de facteurs propres à chaque banque. Le CAC 40 montre si le secteur a fait mieux que l'ensemble des grandes valeurs françaises.

Public visé : un étudiant ou un investisseur particulier qui veut une comparaison claire, sans outil professionnel.

## 3. Séries

| Rôle | Nom | Symbole | Place | Devise | Lien avec l'indice |
|---|---|---|---|---|---|
| Instrument A | BNP Paribas | `BNP.PA` | Euronext Paris | EUR | Membre du CAC 40 |
| Instrument B | Société Générale | `GLE.PA` | Euronext Paris | EUR | Membre du CAC 40 |
| Indice | CAC 40 | `^FCHI` | Euronext Paris | points | Référence |

Source : Yahoo Finance, avec la bibliothèque `yfinance`, sans compte ni clé. Bloomberg est exclu, car toute l'équipe n'y a pas accès.

## 4. Hypothèses sur les données

- **Période :** du 01/12/2025 au 30/11/2026, soit un an.
- **Fréquence :** quotidienne, au cours de clôture.
- **Champs :** `Close`, corrigé des divisions d'actions, et `Adj Close`, corrigé aussi des dividendes.
- **Choix par défaut :** `Close`. Le CAC 40 est un indice de prix qui ne compte pas les dividendes ; il faut comparer des séries de même nature.
- **Jours non cotés :** les week-ends et jours fériés n'ont pas de ligne.
- **Valeurs manquantes :** on garde les dates communes aux trois séries. Aucun cours n'est recopié ni estimé.
- **Valeurs aberrantes évidentes :** un cours vide, nul ou négatif est rejeté et compté dans le rapport de qualité.

## 5. Dashboard prévu

De haut en bas :

1. Titre avec la question posée.
2. Quatre contrôles : période (1, 3, 6 ou 12 mois), métrique, type de cours, source.
3. Message indiquant l'origine réelle des données.
4. Trois cartes, une par série : performance, écart avec l'indice, volatilité, baisse maximale, corrélation.
5. Graphique des trois courbes en base 100 (ou de la métrique choisie).
6. Tableau de qualité des données.

Si les données sont indisponibles, la page affiche un message clair et reste utilisable.

## 6. Backlog

| Ticket | Contenu | Jalon | Développeur | Reviewer |
|---|---|---|---|---|
| #1 | Cahier des charges et modèles GitHub | M0 | Marlon | Joseph |
| #2 | Fondations, environnement et CI | M1 | Joseph | Marlon |
| #3 | Acquisition Yahoo Finance | M2 | Joseph | Marlon |
| #4 | Nettoyage et alignement des trois séries | M2 | Joseph | Marlon |
| #5 | Choix de la source, copie locale et exemple | M2 | Joseph | Marlon |
| #6 | Rendements, base 100 et comparaison | M2 | Marlon | Joseph |
| #7 | Indicateurs de performance et de risque | M2 | Marlon | Joseph |
| #8 | Dashboard Dash | M3 | Marlon | Joseph |
| #9 | Documentation finale et version 1.0.0 | M4 | Marlon | Joseph |

Les critères d'acceptation sont dans chaque ticket : https://github.com/josephgardon/esilv-marketpulse-g07-LaCasucha/issues.

## 7. Lancement et tests

```bash
bash scripts/setup.sh   # installation
bash scripts/run.sh     # dashboard sur http://127.0.0.1:8050
bash scripts/check.sh   # Ruff et pytest
```

## 8. Risques et exclusions

| Risque | Réponse prévue |
|---|---|
| Yahoo Finance indisponible | Copie locale datée, avec un message visible |
| Format de `yfinance` modifié | Versions fixées dans `requirements.txt`, normalisation isolée dans un seul fichier |
| Données fictives prises pour des données réelles | Bandeau d'avertissement, jamais de bascule automatique |
| Retard d'un membre | Tickets courts, dépendances écrites |

**Exclu du projet :** Bloomberg, données intrajournalières, prévisions, conseil en investissement, déploiement en ligne, Docker, base de données.
