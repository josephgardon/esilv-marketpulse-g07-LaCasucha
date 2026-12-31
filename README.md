# MarketPulse

MarketPulse compare deux banques françaises, **BNP Paribas** et **Société Générale**, au **CAC 40** sur un an. Les résultats s'affichent dans un dashboard Dash.

Projet final Python, Git et Linux, ESILV A4. Équipe La Casucha : Marlon Froissart et Joseph Gardon.

- Cahier des charges : [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md)
- Dossier de preuves : [docs/DOSSIER_PREUVES.md](docs/DOSSIER_PREUVES.md)

## Installation et lancement

Il faut Git, un terminal Linux ou macOS (ou Codespaces, WSL) et Python 3.12 ou plus récent. Aucun compte ni clé d'API n'est nécessaire.

```bash
git clone https://github.com/josephgardon/esilv-marketpulse-g07-LaCasucha.git marketpulse
cd marketpulse
bash scripts/setup.sh
bash scripts/run.sh
```

Ouvrir ensuite <http://127.0.0.1:8050>. Dans Codespaces, ouvrir le port 8050 depuis l'onglet « Ports ». `Ctrl+C` arrête l'application.

| Commande | Effet |
|---|---|
| `bash scripts/run.sh` | Données Yahoo Finance en direct |
| `bash scripts/run.sh copie` | Copie Yahoo Finance enregistrée dans le dépôt |
| `bash scripts/run.sh exemple` | Données d'exemple **fictives**, sans réseau |
| `bash scripts/check.sh` | Ruff et pytest, comme dans la CI |
| `.venv/bin/python -m scripts.fetch_data` | Télécharge les cours et met à jour la copie |

## Données

| Série | Symbole Yahoo | Cotation | Rôle |
|---|---|---|---|
| BNP Paribas | `BNP.PA` | Euronext Paris, en euros | Instrument A, membre du CAC 40 |
| Société Générale | `GLE.PA` | Euronext Paris, en euros | Instrument B, membre du CAC 40 |
| CAC 40 | `^FCHI` | Euronext Paris, en points | Indice de référence |

- **Période :** du 01/12/2025 au 30/11/2026, en données quotidiennes. Les dates sont fixes pour que chacun retrouve les mêmes résultats.
- **Si Yahoo ne répond pas :** l'application utilise la dernière copie enregistrée et l'indique. Elle ne passe jamais seule aux données fictives.
- **Dates manquantes :** on garde seulement les dates où les trois séries ont un cours. On ne recopie pas le cours de la veille, car cela créerait de faux rendements nuls.
- **Dividendes :** le CAC 40 suivi est un indice de prix, sans dividendes. Par défaut, on compare donc des cours hors dividendes. Le choix « Dividendes réinvestis » change les actions, mais pas l'indice.

## Calculs

| Indicateur | Formule |
|---|---|
| Rendement quotidien | `P(t) / P(t-1) - 1` |
| Base 100 | `P(t) / P(0) × 100` |
| Performance cumulée | `P(t) / P(0) - 1` |
| Écart avec l'indice | performance de l'instrument − performance de l'indice, en points |
| Ratio instrument / indice | base 100 de l'instrument / base 100 de l'indice × 100 |
| Volatilité annualisée | écart-type des rendements quotidiens × √252 |
| Baisse maximale | plus forte baisse depuis un plus haut |

## Organisation du code

```text
src/config.py      instruments, période, chemins des fichiers
src/data/          téléchargement (yahoo), nettoyage et alignement (quality), choix de la source (loader)
src/analytics/     rendements, base 100, comparaison, indicateurs
src/app/           graphique (figures), page (layout), lancement et callback (main)
tests/             tests sans accès au réseau
scripts/           installation, lancement, vérifications, téléchargement
```

Les données passent toujours dans le même ordre : `charger_prix` → `nettoyer_prix` → `aligner_prix` → `choisir_periode` → calculs → dashboard.

## Qualité et versions

Chaque Pull Request lance deux jobs : `lint` (Ruff) et `tests` (pytest). Les versions suivent SemVer. Le tag est créé à la main depuis l'onglet Actions, workflow « Release », après la dernière fusion dans `main`.

## Usage de l'IA

L'intervenant a autorisé l'usage de l'IA. Nous avons donc utilisé l’ia pour nous aider sur la partie code. Nous avons ensuite pris le temps de comprendre chaque partie de ce code.
## Limites connues

- Yahoo Finance est une source gratuite sans garantie : elle peut être lente, bloquée ou corrigée après coup.
- Un an de données ne suffit pas pour conclure sur l'avenir. Le résultat dépend aussi de la date de départ.
- BNP Paribas et Société Générale font partie du CAC 40 : une part de leur corrélation avec l'indice vient de là.
- Bloomberg n'est pas utilisé, faute d'accès pour tous.
- L'application est prévue pour un usage local, pas pour être mise en ligne.
