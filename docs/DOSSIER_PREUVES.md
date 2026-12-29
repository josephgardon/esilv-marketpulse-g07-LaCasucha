# Dossier de preuves

## Équipe

| Élément | Lien |
|---|---|
| Dépôt | https://github.com/josephgardon/esilv-marketpulse-g07-LaCasucha |
| Cahier des charges | [PROJECT_SCOPE.md](PROJECT_SCOPE.md) |
| Dernière CI réussie sur `main` | https://github.com/josephgardon/esilv-marketpulse-g07-LaCasucha/actions |
| Version remise | https://github.com/josephgardon/esilv-marketpulse-g07-LaCasucha/releases/tag/v1.0.0 |
| Issue et PR représentatives | Relecture de la PR #10 → Issue #13 → correction dans la PR #19 |

Lancement : `bash scripts/setup.sh`, puis `bash scripts/run.sh`.

## Contributions individuelles

| Membre | Tickets et PR développées | PR relues | Ce que j'ai changé ou vérifié, et pourquoi |
|---|---|---|---|
| Marlon | #14, #15, #16, PR 8, PR 9 | #10, #11, #12, #18, #19 | Cahier des charges (#14), calculs financiers (#15 : rendements, base 100, écart et ratio avec l'indice ; #16 : volatilité, baisse maximale, corrélation), dashboard Dash (#20) et version finale. En relisant la PR #10, j'ai vu que NOMS répétait les symboles : j'ai ouvert l'Issue #13, corrigée par Joseph dans la PR #19. |
| Joseph | #10, #11, #12, #18, #19 | #14, #15, #16, PR 8, PR 9 | Environnement, scripts et CI (#10), téléchargement Yahoo (#11), nettoyage et alignement des trois séries (#12), choix de la source avec la copie Yahoo du 29/12/2026 (#18), correction de NOMS (#19, Issue #13). En relisant la PR #20, j'ai relancé les tests en local (45 réussis), puis j'ai fait la vérification sur un clone propre. |

## Vérification sur un clone propre

| Vérification | Résultat | Fait par, le |
|---|---|---|
| `git clone` puis `bash scripts/setup.sh` | OK, installation terminée | Joseph, 29/12/2026 | 
| `bash scripts/check.sh` | OK, 45 tests réussis | Joseph, 29/12/2026 |
| `bash scripts/run.sh` avec Yahoo Finance | OK, dashboard lancé, 765 lignes reçues de Yahoo | Joseph, 29/12/2026 |
| `bash scripts/run.sh copie` sans réseau | OK, dashboard lancé, copie du 29/12/2026 (765 lignes) | Joseph, 29/12/2026 |
