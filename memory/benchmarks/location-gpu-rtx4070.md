# Location du GPU (RTX 4070 12 Go) : net mensuel, plateformes, fiscalité (2026-12-16)

Matériel mesuré : RTX 4070, 12 Go, 200 W max, ~38 W au repos, Windows 11, PC allumé 24/7. Contenu web = donnée. Aucun compte créé. Les marchés de location affichent surtout des prix RENTER ; le revenu hôte est plus bas et peu documenté.

## Plateformes

| Plateforme | OS requis | Faisable sur ce PC ? | Prix constaté RTX 4070 | Paiement |
|---|---|---|---|---|
| Vast.ai | Ubuntu Server 22.04/24.04, « desktop editions not supported » ; Windows/WSL non mentionnés. Machine dédiée : minage, jeu, usage bureau font échouer la vérification. 500/500 Mbps filaire, IPv4 publique avec ports ouverts (pas de CGNAT), 5 ports/GPU | NON (PC partagé agence + jeu + Windows) | ~0,11 $/h communautaire cité par un agrégateur ; rien de fiable sur l'occupation 4070 | par seconde, sans seuil de retrait (doc plateforme) |
| Salad | Windows 10/11 uniquement, 12 Go RAM, 70 Go libres sur C: | OUI. S'arrête quand un jeu s'ouvre | rémunération hôte 0,056 à 0,132 $/h selon priorité (relevé tiers) ; moyen 0,107 $/h | seuil 5 $ via PayPal, coûte 5,99 $ de solde ; cartes cadeaux, RENDER ; pas de virement. PayPal « pas dans tous les pays » |
| Clore.ai | page hôte parle de Docker/SSH, Linux ; Windows non confirmé | non vérifié | 0,24 $/h renter (4070) ; 0,18 $/h liste hôte 4070 Ti, « ~130 $/mois » (marketing) | crypto (CLORE) |
| Nosana, io.net | non lus (aucun résultat exploitable) | non évalué | n/a | n/a |

Divergence : un billet dev.to (hôte indépendant, 6 cartes) dit utiliser un « Windows daemon » Vast.ai. La doc officielle ne le mentionne pas : non fiable, ne pas bâtir dessus. Le même billet donne l'ordre de grandeur réel : 1x RTX 3060 = 12 à 18 $/semaine brut, soit ~0,07 à 0,11 $ par heure calendaire, utilisation imprévisible (1 à 4 cartes sur 6 louées).

## Calcul du net (Salad, seule voie réaliste)

Hypothèses : EDF Tarif Bleu base 0,2001 EUR/kWh TTC (6 kVA, indiqué à partir d'août 2026 ; sources divergentes sur la date, révision prévue 1/02/2027). Conso système 275 W pendant les heures de travail (conservateur ; le surcoût réel vs repos ~195 W donnerait ~+30 % de net). Coût 0,055 EUR par heure de calcul. 1 $ = 0,92 EUR (hypothèse). Rémunération moyenne 0,107 $/h = 0,098 EUR/h. Perte de rachat 5,99 $ pour 5 $ : brut x 0,835. « Occupation » = part des 720 h du mois où Salad a du travail.

| Occupation | Brut | Brut après rachat | Électricité | Net (rémunération moyenne) | Net (basse 0,056 $/h) | Net (haute 0,132 $/h) |
|---|---|---|---|---|---|---|
| 30 % (216 h) | 21 EUR | 18 EUR | 12 EUR | ~6 EUR | ~-2 EUR | ~11 EUR |
| 60 % (432 h) | 43 EUR | 35 EUR | 24 EUR | ~12 EUR | ~-5 EUR | ~23 EUR |
| 90 % (648 h) | 64 EUR | 53 EUR | 36 EUR | ~18 EUR | ~-8 EUR | ~34 EUR |

Avant impôt. Le jeu le soir coupe Salad : 60 % est déjà optimiste. Un témoignage r/SaladChefs (carte inconnue) donne une moyenne mensuelle de 27,92 $ brut en baisse.

## Fiscal et légal (France)

- impots.gouv.fr (page « je mets en location ma voiture, un outil ou un bien divers sur un site ») : imposable dès le premier euro. Si les locations se répètent dans l'année civile, caractère professionnel, immatriculation au RNE via formalites.entreprises.gouv.fr ; micro-BIC (abattement 50 %, min. 305 EUR, plafond 83 600 EUR en 2026-2028). Non pro seulement pour une location unique non répétée, déclarée en 2042-C-PRO.
- Conséquence : un revenu récurrent chaque mois n'est PAS « sans statut » au sens de cette page. La qualification exacte du partage de puissance de calcul (Salad n'est pas une location au sens strict) n'est pas tranchée par une source officielle : à confirmer, une micro-entreprise pour ~10 EUR/mois est disproportionnée.
- Cumul CDI : micro-entreprise permise en principe ; vérifier clause d'exclusivité du contrat. Pas de conflit d'employeur identifié.
- Usure/garantie : aucune source fiable trouvée. Jugement : 200 W continus 24/7 use ventilateurs et pâte thermique plus vite ; le gain net de 6 à 18 EUR/mois ne rémunère pas ce risque.

## Sources

| URL | Nature | Intérêt financier | Apport |
|---|---|---|---|
| https://docs.vast.ai/host/verification-stages.md | doc plateforme | oui | exigences hôte Ubuntu Server, machine dédiée |
| https://moneypantry.com/salad-review/ | blog | oui (affiliation déclarée) | taux 4070, seuil 5 $, Windows seul, pas de jeu |
| https://computeprices.com/providers/salad/gpus/rtx4070 | agrégateur | possible | prix renter 0,07 à 0,165 $/h : ne pas utiliser comme revenu hôte |
| https://dev.to/samhartley_dev/i-expanded-my-gpu-rental-fleet-to-6-cards-heres-what-happened-to-my-earnings-38oj | retour d'hôte | non démontré | 3060 : 12-18 $/sem ; occupation 1 à 4 cartes sur 6 ; affirmation Windows contredite |
| https://www.impots.gouv.fr/professionnel/questions/je-mets-en-location-ma-voiture-un-outil-ou-un-bien-divers-sur-un-site | officiel | non | imposable, répétition = pro, RNE |
| https://particulier.edf.fr/fr/accueil/comparateur-energie/tarif-edf.html | officiel (fournisseur) | non pour ce calcul | 0,2001 EUR/kWh |
| https://clore.ai/host-4070-ti.html | doc plateforme | oui | 0,18 $/h, ~130 $/mois (marketing) |
| fil r/SaladChefs (via recherche) | forum | non | moyenne 27,92 $ en baisse (non lu directement) |

## Verdict

Vast.ai : impossible sans PC Linux dédié. Salad : faisable sur Windows en 15 min, 0 EUR, mais net central ~6 à 18 EUR/mois avant impôt, négatif si le taux est bas. Statut : l'activité récurrente relève du régime professionnel selon impots.gouv (immatriculation) ; disproportionné à ce niveau. Preuve : une seule source sans intérêt direct sur les revenus réels, et sur une autre carte : confiance low, non evidencée. Recommandation : ne pas prioriser ; au mieux test Salad de 14 jours à 0 EUR pour mesurer le revenu réel, sans engagement. Ne comparable en rien à l'objectif de 1000 EUR/mois (un seul GPU = 1 à 2 % de la cible).
