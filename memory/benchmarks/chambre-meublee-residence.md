# Benchmark : chambre meublée dans sa résidence principale (IdF) - 2026-12-15

Piste : `chambre-meublee-residence` (pipeline : 29/45, confiance med). Vérifié par web, sans inscription. Logement de Baptiste INCONNU : tout est conditionnel.

## Sources (intérêt financier : OUI = vend ou tire un revenu)

| # | URL | Type | Intérêt | Constat |
|---|---|---|---|---|
| 1 | https://www.service-public.gouv.fr/particuliers/vosdroits/F32744 | officiel | non | Location habituelle d'une pièce de la résidence principale : revenus non déclarés si la pièce est la résidence principale du locataire ET loyer sous plafond hors charges. Plafond IdF : 213 EUR/m2/an (2025), **215 EUR/m2/an (2026)** ; autres régions 159. Exemple officiel : 15 m2 en IdF = 3 225 EUR/an = 268,75 EUR/mois. Location occasionnelle (personnes de passage) : exonérée si <= 760 EUR TTC/an. Dispositif "ouvert jusqu'au 31/12/2026", aucune prolongation indiquée. |
| 2 | impots.gouv.fr (page "louer une partie de ma résidence principale en meublé", via recherche ; bloque nos outils) citant BOI-BIC-CHAMP-40-20 §160, version 19/08/2026 | officiel | non | Confirme 215 EUR/m2 IdF et 159 hors IdF pour 2026. Texte BOFiP non lu directement. |
| 3 | https://www.legifiscal.fr/placements/immobilier/investissements-locatifs/locations-en-meuble-champ-dapplication-et-exonerations.html | blog | non | Plafond dépassé = tout le loyer imposable (pas de franchise partielle). |
| 4 | https://www.pap.fr/annonces/appartement-paris-17e-r454002574 et autres annonces PAP (15e 550 EUR/10 m2, 17e 590-750 EUR) | plateforme | oui | Chambres meublées Paris 10-13 m2 : 480-750 EUR/mois. |
| 5 | https://www.locservice.fr/paris-75/location-chambre-paris-20/2518395 (et 18e, 13e, 06e, 07e) | plateforme | oui | Chambres chez l'habitant Paris : 650 EUR (20e, 10 m2, cc) à 1 100 EUR (20e, 12 m2, cc). |
| 6 | Annonces petite couronne (via recherche) : Antony 9,5 m2 650 EUR tout compris ; Kremlin-Bicêtre 10 m2 760 EUR ; Meudon 17 m2 550 EUR (chez l'habitant, bail 12 mois) | plateforme | oui | Petite couronne : ~550-760 EUR/mois, échantillon de 3, non statistique. |
| 7 | https://www.nexco-expertise.com/lmnp-siret-non-obligatoire et https://www.moneyvox.fr/impot/actualites/107074/location-meublee-pourquoi-vous-devez-absolument-immatriculer-votre-activite-en-2026 | cabinet / presse | oui / non | LMNP : immatriculation guichet unique INPI (SIRET) sous 15 j, gratuite, "aucune exception micro-BIC". Le cas "chambre exonérée art. 35 bis" n'est PAS traité : non tranché. |
| 8 | https://www.service-public.gouv.fr/particuliers/vosdroits/F1190 | officiel | non | Fetch tombé sur une autre fiche (Epide) ; sous-location non relue. Règle connue (loi 1989 art. 8 : accord écrit du bailleur sur la sous-location et le loyer) non revérifiée aujourd'hui. |

## Constats

(a) Exonération art. 35 bis : existe en 2026 (plafond 215 EUR/m2/an IdF). Fin annoncée au 31/12/2026 sur service-public ; je n'ai trouvé aucune confirmation de la loi de finances 2026 ni de prorogation : pour 2027, considérer le revenu imposable.
(b) La chambre doit être la résidence principale du locataire (bail d'habitation meublé). Locataire de son propre logement : accord écrit du bailleur obligatoire et loyer de sous-location plafonné au prix payé (non revérifié aujourd'hui).
(c) Statut : micro-entreprise non requise, mais si exonération non applicable = LMNP micro-BIC (abattement 50 %, seuil 77 700 EUR en 2025) avec immatriculation INPI/SIRET exigée par les sources 2026 ; point non tranché pour le cas exonéré.
(d) Marché : demande réelle, 550-760 EUR/mois en petite couronne, 650-1 100 EUR Paris (dizaines d'annonces par plateforme). Mais ces loyers sont 2 à 4 fois au-dessus du plafond : chambre 12 m2 = 215 EUR/mois max pour rester exonéré.
(e) Deux voies : (1) loyer <= plafond (~180-270 EUR/mois, 0 impôt, 0 démarche) ; (2) loyer de marché ~600 EUR : micro-BIC, base imposable 300 EUR, impôt ~30 % TMI + 17,2 % PS = ~140 EUR, net ~460 EUR/mois avant eau/électricité (~40-60 EUR), soit ~400 EUR. Heures : ~5 h de mise en place puis ~2 h/mois.
Variante sans chambre libre : écartée. Airbnb/chambre de courte durée : autre fiscalité (BIC meublé de tourisme, abattement 30 %, seuil 15 000 EUR pour non classé), hors piste.

## Note

| Critère | Note | Raison |
|---|---|---|
| Délai 1er euro (x2) | 3 | ~30-45 j si chambre libre ; sinon impossible |
| Preuve (x2) | 3 | Règles officielles + annonces ; fin 2026 et statut SIRET non tranchés |
| Revenu | 3 | ~400 EUR/mois net en voie 2 |
| Coût | 5 | 0 EUR |
| Heures | 4 | 5 h puis 2 h/mois |
| Automatisation | 2 | Gestion locataire, état des lieux |
| Risque | 3 | Cohabitation, bail, dispositif temporaire |

Total = 6+6+3+5+4+2+3 = **29/45**, confiance med. Passe à 0 effectif si Baptiste n'a pas de chambre libre ou de droit à louer.
Question : « As-tu une chambre libre dans un logement dont tu es propriétaire, ou dont le bail autorise par écrit la sous-location ? (oui/non) »
