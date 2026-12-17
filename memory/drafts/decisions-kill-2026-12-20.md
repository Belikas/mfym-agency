# Décisions préparées pour les kill dates du 20-21/12 (rédigé le 17/12)

À appliquer par le run du 20/12 07:30 (exp-02, exp-03) et du 21/12 07:30 (exp-06), **seulement si rien n'a bougé d'ici là** (A-04, A-07, T-08 toujours sans réponse). Si Baptiste répond avant, ce fichier est caduc.

## Constat commun
Les trois seuils se mesurent **à partir de la publication** (exp-02 : 21 j après publication ; exp-03 : 14 j après ; exp-06 : argent reçu après mise en vente). Aucun des trois n'a été publié. Leur hypothèse n'a donc jamais été testée : les « tuer » enregistrerait un faux négatif dans le journal, et les prolonger d'office laisse croire qu'ils tournent.

## Décision recommandée : `parked`, pas `killed`
| test | décision le 20-21/12 | raison | condition de reprise |
|---|---|---|---|
| exp-02 ComeUp | parked | jamais publié, livrables prêts (critique 4/5) | oui à A-07 → republier, nouvelle kill date = publication + 21 j |
| exp-03 Gumroad | parked | jamais publié, post n8n prêt | oui à A-04 + compte community.n8n.io → kill date = publication + 14 j |
| exp-06 vente d'affaires | parked | aucune photo reçue (T-08, J+21) | photos reçues → annonces sous 24 h, kill date = mise en ligne + 21 j |

Effet : 0 test réellement en cours. exp-04 (A-09) reste `blocked` jusqu'au 31/01, mais Fortuneo n'est plus jouable après le 20/12 → basculer A-09 sur le repli BoursoBank le 21/12 (même question, sans relance Telegram supplémentaire : le digest la porte déjà).

## Pour la revue hebdo du 20/12 (même jour)
- 4 semaines de silence Telegram, 0 h livrée. Chaque run quotidien ne fait plus que revérifier des pistes à 21-30/45 qui exigent toutes Baptiste à un moment. Valeur marginale faible.
- Proposition à trancher par l'hebdo : appliquer aussi au run de 07:30 la règle `skipped_idle` (`scripts/nothing_new.py`) tant que rien n'arrive de Baptiste, avec un run complet garanti le dimanche. Économise le quota Max sans perte : tout ce qui est faisable sans lui est déjà prêt.
- Ne pas envoyer de nouvelle demande : la règle « une seule demande à la fois » tient ; le canal qui marche est le chat (04/12).
