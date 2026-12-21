# Rachat de jours de RTT (monétisation) — vérification en source primaire, 21/12/2026

Legifrance, urssaf.fr, impots.gouv.fr et BOSS bloquent les outils (403/ECONNRESET). Primaire lu : texte adopté AN n° 412 (PLFSS 2027), DREETS Normandie, code.travail.gouv.fr. Le reste = secondaire (Tissot, Lefebvre, CMS), signalé comme tel.

## 1. Base légale et dates — confiance med
- Base : loi 2022-1157 du 16/08/2022 (LFR 2022), art. 5. Jours de repos acquis depuis le 01/01/2022.
- Fin 2025 prorogée à fin 2026 par LF 2025 (loi 2025-127 du 14/02/2025, art. 8) : source secondaire Tissot https://www.editions-tissot.fr/actualite/droit-du-travail/mon-salarie-peut-il-renoncer-a-des-jours-de-repos-contre-monetisation (le DREETS, daté 2022, dit encore 2025).
- PRIMAIRE : PLFSS 2027, texte définitif adopté le 18/12/2026 (T.A. n° 412, art. 9, II) : à l'art. 5 I de la loi 2022-1157, "et jusqu'au 31 décembre 2026" est supprimé ; le régime social est inscrit au CSS (L241-17 9°, L241-18 2°, L241-18-1) https://www.assemblee-nationale.fr/dyn/17/textes/l17t0412_texte-adopte-provisoire.pdf
- Dossier : adoption définitive le 18/12/2026 (49.3, motion rejetée) https://www.assemblee-nationale.fr/dyn/17/dossiers/PLFSS_2027
- NON acquis : saisine du Conseil constitutionnel annoncée (Lecornu + parlementaires), puis promulgation au JO avant le 31/12. Un cavalier social peut être censuré. Je n'ai pas pu lire la décision ni le JO.
- Volet IR (plafond 7 500 €) : couvert par la suppression de la date à l'art. 5, mais le PLF 2027 (autre texte, report possible à 2029 selon presse) n'est pas vérifié. Confiance low sur ce point.
- Conclusion : jours acquis jusqu'au 31/12/2026 = couverts dans tous les cas (régime actuel). Après : probablement permanent, à confirmer au JO.

## 2. Conditions — confiance high (DREETS) / med
- Demande émanant du salarié ET accord de l'employeur obligatoires ; refus possible, sans motif, en tout ou partie https://normandie.dreets.gouv.fr/Les-jours-de-RTT-peuvent-etre-monetises-en-accord-avec-l-employeur
- Pas d'accord collectif exigé (ni taille d'entreprise) ; jours issus d'un accord RTT ou, à défaut, d'une décision unilatérale. Écrit non obligatoire mais conseillé et l'employeur doit pouvoir le produire (Tissot Q&A ministère, secondaire).
- Forfait-jours : hors régime de faveur ; seule la renonciation de l'art. L3121-59 (écrit, avenant annuel, majoration >= 10 %) https://code.travail.gouv.fr/code-du-travail/l3121-59 (Tissot : pas d'exonérations du régime heures sup). Confiance med.
- Exclus : jours placés sur CET, congés payés.

## 3. Rémunération — confiance med/high
- Majoration >= taux de la 1re heure sup : 25 % par défaut, 10 % minimum si accord de branche/entreprise (DREETS).
- Social : réduction de cotisations salariales (~11 % type heures sup) ; CSG/CRDS dues ; déduction patronale forfaitaire seulement < 20 salariés (DREETS). Pas imputé sur le contingent d'heures sup.
- Fiscal : exonération d'IR plafonnée à 7 500 €/an, commune avec les heures sup (DREETS).

## 4. Calcul indicatif (hypothèses : jour = brut mensuel / 21,67 ; +25 % ; charges salariales ~22 % réduites d'~11 pts ; IR nul ; prélèvement à la source nul)
- 2 500 €/mois : 115 €/j x 5 = 577 € x 1,25 = ~721 € brut, net ~ 640 € (supplément vs jours non pris).
- 3 200 €/mois : 148 €/j x 5 = 738 € x 1,25 = ~923 € brut, net ~ 810 €.
- Ordre de grandeur seulement (±10 %) ; fiche de paie réelle fait foi. Confiance med.

## 5. Pièges
- Employeur refuse : aucun recours. Annuel et plafonné au solde de RTT (souvent 5-12 j) : revenu ponctuel, non récurrent.
- On renonce à du repos : les jours sont travaillés, pas "gratuits".
- Paiement sur la paie suivante, pas immédiat. CET et forfait-jours exclus du régime favorable. Ne pas retarder la demande : décision du Conseil constitutionnel incertaine.
- On ignore si Baptiste a des RTT, son type de contrat (forfait heures/jours) et la position de son employeur.

## 6. Pratique réelle — confiance low
- Aucun témoignage salarié/CSE/syndicat indépendant trouvé (recherches forum et CSE vides ; seulement avertissements : WTTJ sur le consentement forcé). La seule preuve est juridique (texte), pas l'acceptation en pratique. Conformité à CLAUDE.md : preuve de pratique insuffisante.

## Note recommandée (grille pipeline, /45 pondéré)
- time_to_first_euro 3 (x2) : paie de janvier si accord rapide.
- evidence 3 (x2) : texte primaire solide, pratique non prouvée, sort 2027 en attente du CC.
- monthly_revenue 1 : ~640-810 € net une fois par an, ~55-70 €/mois lissé.
- startup_cost 5 ; baptiste_hours 5 (1 message) ; automation 1 ; risk 3 (refus, CC).
- Total = 6+6+1+5+5+1+3 = 27/45 (vs 32 actuel). Recommandation : test à coût zéro d'un message, pas une piste vers +1 000 €/mois. Conditionnel : Baptiste a des RTT et n'est pas au forfait-jours.

## Brouillon de message (RH/paie)
Bonjour [prénom],
Dans le cadre du dispositif de monétisation des jours de repos (art. 5 de la loi n° 2022-1157 du 16/08/2022), je souhaite renoncer à [N] jours de RTT acquis en 2026 et non pris, contre rémunération majorée selon les règles applicables dans l'entreprise.
Serait-il possible de les inclure sur la paie de [janvier/février 2027] ?
Merci de me confirmer votre accord (ou non) par écrit, ainsi que le taux de majoration retenu.
Cordialement,
[Nom]
