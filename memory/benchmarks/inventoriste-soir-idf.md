# Benchmark — inventoriste soir/week-end IDF (piste `inventoriste-soir-rgis`)

Date : 2026-12-14. Limite de la vérification : les pages d'offres France Travail (212BNYL, 212BJTF, 6140344), Wizbii (-116) et Randstad Pierrelaye renvoient 404/410 à l'ouverture directe ; Indeed et Glassdoor renvoient 403. Les constats viennent donc des extraits de recherche, pas de pages lues. Aucune offre IDF n'a pu être confirmée ouverte aujourd'hui.

## Sources

| Source | Type | Intérêt financier | Constat |
|---|---|---|---|
| candidat.francetravail.fr/offres/recherche/detail/212BNYL | offre publique (404 en direct) | non | RGIS : horaires décalés (soir et nuit), inventaire de 4-6 h, 3 inventaires minimum/semaine de 5 h max hors déplacement, plannings selon dispo, véhicule société (conducteur payé, passagers remboursés), débutants acceptés |
| fr.indeed.com/cmp/Rgis-33e70c98 | fiche entreprise (403 en direct) | non (agrégateur, pubs) | Note 3,2/5 (~7,3 k avis). 4 offres CDD temps partiel à 12,31 EUR/h : Créteil 94, Melun 77, Maurepas 78, Gennevilliers 92. Ancienneté « 23-25 jours » à la date d'indexation : non confirmé ouvert. Mentions après-midi, nuit, week-end |
| wizbii.com/company/rgis/job/inventoriste-auditeur-en-inventaire-h-f-91, -116 | job board (404) | oui (recrutement) | CDD 2-6 mois, 15-20 h/sem, 12,31 EUR brut/h, paie tous les 15 jours ; points de dépose Créteil, Melun, Évry, Combs-la-Ville |
| randstad.fr/emploi/q-inventoriste/ (lu le 14/12) | intérim | oui | Aucun inventoriste IDF. Seulement : magasinier-gestionnaire Saint-Ouen (intérim, 2 000-2 200 EUR/mois, 16/11, hors sujet) ; inventoristes Doubs et Nord à 12,51 EUR/h |
| INVENT France via recherche | offre | oui | Chefs d'équipe itinérants Quincy-sous-Sénart, CDD temps plein du 17/09 au 27/11/2026 : fini, et temps plein |
| service-public.gouv.fr/particuliers/vosdroits/F1911 (lu) | officiel | non | Max 48 h/sem, moyenne 44 h sur 12 sem, 10 h/jour, pause 20 min dès 6 h. Le repos de 11 h n'y figure pas (règle connue du Code du travail L3131-1, non relue ici). Cumul d'emplois renvoyé à une autre fiche |
| Glassdoor fr RVW4501535 (403) | avis | non | Titre « trajets très longs pour peu d'heures payées », mais États-Unis, 2014 : non transposable |
| Indeed Ivalis (autre société) | avis | non | « Trajet non rémunéré » : concerne Ivalis, pas RGIS. Indeed RGIS : un avis mentionne des heures de transport non payées (extrait de recherche, non relu) ; un autre dit l'inventaire est un complément pour un salarié depuis plusieurs années |

Non trouvés : aucune offre Orone, Inventaires Vision, Ayming (inventoriste) en IDF ; aucun fil Reddit/forum ; aucune annonce « inventaire de janvier » IDF. Intérim : un poste à Pierrelaye (95) publié le 27/08, maintenant en 410.

## Compatibilité avec un CDI de jour
- Minimum RGIS : 3 inventaires/semaine x ~5 h = 15 h + déplacements (hors paie pour les passagers selon le texte). Avec un CDI 35 h : 50 h de travail effectif par semaine, au-dessus du plafond de 48 h. Il faudrait rester sous 13 h/sem, donc en dessous du minimum imposé.
- Repos de 11 h : un inventaire de soir/nuit finit entre 23 h et 2 h ; avec un début de CDI à 9 h, le repos tombe à 7-10 h. Illégal au moins 2 soirs sur 3, et fatigue.
- Le CDI peut contenir une clause d'exclusivité ou de loyauté, à relire avant toute candidature.
- Le samedi seul est compatible, mais il ne remplit pas le minimum de 3 inventaires.

## Net mensuel plausible (2 soirs + 1 samedi = 3 inventaires x 5 h)
15 h x 4,33 = 65 h/mois x 12,31 = ~800 EUR brut. Net avant impôt ~78 % = ~620 EUR. IR (tranche 11-30 %) : ~430-550 EUR. Heures de trajet gratuites en plus : ~+1 à 2 h par inventaire, soit un taux réel ~7-8 EUR/h. L'estimation de 600 EUR est un plafond, pas un cas médian ; avec la limite des 48 h, ~13 h/sem donne ~520 EUR net avant impôt.

## Alternative : intérim d'inventaire ponctuel (samedi/dimanche, janvier)
Aucune offre IDF trouvée. Le seul indice est hors IDF (Doubs, comptage 7/01/2027, 8-12 h, 12,51 EUR/h). Hypothèse non vérifiée : les inventaires de fin d'année se concentrent en janvier. Un test se fait en inscrivant Baptiste auprès des agences, ce qui n'est pas fait ici. Gain probable : 4 h x 12,5 = 50 EUR brut par samedi.

## Verdict
Piste dégradée. L'offre existe (RGIS recrute en continu à 12,31 EUR/h, avec des CDD temps partiel affichés en IDF) mais le format imposé (3 inventaires/sem, soir/nuit) entre en conflit avec un CDI de jour sur 48 h et 11 h de repos. Le gain réel est ~400-500 EUR net, pas 600. À ne pas lancer tel quel ; à tester seulement en version samedi uniquement (agences d'intérim, janvier). Evidenced : false. Confiance : low (offres IDF non relues en direct, pas d'avis RGIS France exploitables).

## Re-notation (1-5)
| Critère | Avant | Après | Justification |
|---|---|---|---|
| time_to_first_euro (x2) | 4 | 3 | Embauche + formation + paie bimensuelle : ~4-5 sem, et la candidature n'est pas confirmée ouverte |
| evidence (x2) | 4 | 3 | Une source sans intérêt (France Travail) lue seulement par extrait ; Indeed non relu ; zéro offre IDF confirmée aujourd'hui |
| monthly_revenue | 3 | 2 | ~400-520 EUR net sous la limite des 48 h |
| startup_cost | 5 | 5 | 0 EUR |
| baptiste_hours | 1 | 1 | 15 h + trajets : ~20 h/sem, nuits, en plus du CDI (déjà 1 avant) |
| automation | 1 | 1 | Aucune |
| risk | 3 | 2 | Dépassement 48 h / 11 h, clause CDI, fatigue, heures aléatoires |
Total (x2 sur les deux premiers) : 6+6+2+5+1+1+2 = 23/45 (avant 29).

## Premier test (version légère, sans 3 inventaires/semaine)
- Hypothèse : une mission d'inventaire du samedi ou dimanche en janvier est accessible en IDF via intérim ou RGIS, et rapporte >= 10 EUR/h réels trajet compris.
- Action : 2 appels/candidatures (agence RGIS Créteil ou Gennevilliers + 1 agence d'intérim logistique) demandant : minimum hebdo, autorisation du week-end seul, trajet payé, heure de fin. Relire la clause d'exclusivité du CDI.
- Métrique : nombre de missions week-end proposées et taux réel.
- Seuil de réussite : >= 4 samedis proposés en janvier, sans minimum hebdo, >= 12 EUR brut/h.
- Kill date : 2027-01-11. Sinon, piste classée « incompatible CDI ».
- Heures de Baptiste : ~2 h (appels + CV) ; si succès, ~5 h par samedi.
