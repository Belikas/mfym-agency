# Extension Chrome logistique : demande réelle (29/11/2026)

Méthode : fiches CWS récupérées en HTML (cookie de consentement), chiffres lus sur la page (users, note, nb d'avis, "Updated"). Recherche CWS native non exploitable (JS) : les concurrents viennent de recherches web, liste non exhaustive. Avis : seuls 2 jeux lisibles (AfterShip, Tracking Number).

## (a) Suivi en masse multi-transporteurs

| Extension | Users | Note (avis) | MAJ | Prix |
|---|---|---|---|---|
| Tracking Number (jmakaoiamffmcilmpdndjpjdanjhfheh) | 2 000 | 3,9 (108) | 11/05/2026 | gratuit |
| AfterShip Track (jhemehieldlehgkhlhfbehfgopklgmad) | 761 | 3,5 (4) | 31/10/2022 | gratuit, jusqu'à 50 numéros |
| Package Tracking Tab (nglfnhfegjiidpmjigpcdekccoamckka) | 20 | 0 (0) | 09/10/2025 | n.d. |
| TrackPack (bljnagpbbpdkdljdladoggcokfipcdal) | 13 | 5 (peu) | 15/01/2026 | n.d. |
| Package Pulse (cmgpkcigambemnlhbcdgcjpekhlmcglb) | 13 | 5 (peu) | 14/11/2026 | n.d. |
| ParcelTracking (cmbloghocihhdnlabffnjecnkjhpmlho) | 7 | 3,0 (2) | 17/09/2026 | gratuit, sans compte, colle plusieurs numéros |
| Live Package Tracker (fbagdbeljnlejmhfgmapelbamfcfclcl) | 10 000 (snippet de recherche, fiche vide à l'ouverture) | 1,0 (10) | ? | ? |
| Post Track, eTrack, Track&Trace Parcel Manager | fiches non chargeables (retirées ou bloquées) | | | |

Plaintes (AfterShip, avis lisibles) : saisie manuelle des numéros, pas de scan Gmail, statut absent après ajout (il faut cliquer vers le site du transporteur), liste inaccessible tant qu'aucun colis n'est ajouté. Les avis de Tracking Number sont hors-sujet (spam type vente de matériel) : note peu fiable.
Alternatives gratuites hors CWS : Ship24 (10 numéros collés), AfterShip web (200 collés, CSV en payant), Parcel Monitor (gratuit, 1 100 transporteurs), 17TRACK (batch). Le besoin "coller une liste" est déjà couvert gratuitement en web.
Demande sans intérêt financier : un fil MacRumors (apps de suivi, "Parcel" à 4,99 €/an, tout suivre au même endroit) : demande grand public réelle mais servie par des apps mobiles. Aucun fil forum/HN/SE trouvé sur le suivi en masse en contexte pro (HN : 0 résultat).
**Verdict : saturé en gratuit, pas de demande démontrée pour une extension payante.** Le leader CWS fiable fait 2 000 users, gratuit, note 3,9.
Revenu plausible : 1 % de 2 000 = 20 payants x 3-5 €/mois = 60-100 €/mois brut (~45-75 € net après frais et cotisations). Si le "10 000" de Live Package Tracker est exact : 100 payants = 300-500 €/mois, mais note 1,0 donc non fiable.
Confiance : med (chiffres CWS lus directement ; liste de concurrents incomplète).

## (b) Validateur / générateur SSCC/EAN/GTIN dans la page

| Extension | Users | Note (avis) | MAJ | Prix |
|---|---|---|---|---|
| GTIN Check Snap (gbdpkaghdibhkcggicikgaoocpccnadj) | 3 | 0 (0) | 24/05/2026 | gratuit, local, UPC/EAN/GTIN/ISBN, pas de SSCC |
Autres : aucune extension CWS SSCC trouvée. Hors CWS : SSCC Pro Vision (birth1mark.github.io/sscc-check, web, gratuit), calculatrice officielle GS1 (gs1.org/services/check-digit-calculator), add-on Google Workspace "GTIN & EAN Check", AIDC Toolkit (Workspace), Barcode Studio (Firefox, génération sans validation GS1). Aucun avis exploitable (0 avis au total).
Demande sans intérêt financier : Stack Overflow, "How do I validate a UPC or EAN code?" (62 038 vues, score 30, https://stackoverflow.com/questions/10143547) ; "Calculate a GS1 check digit in SQL Server" (3 884 vues) ; "checkdigit gs1-128 SSCC" (1 274 vues, 2023, https://stackoverflow.com/questions/77345568) ; "GS1-128 ZPL check digit" (8 687 vues). Ce sont des développeurs qui codent l'algorithme, pas des opérateurs qui cherchent une extension. HN : seul un Show HN de 2016 (2 points).
**Verdict : pas de demande pour une extension payante.** Le trou CWS existe (aucun SSCC) mais le leader a 3 users, le calcul est un mod-10 de 10 lignes, la référence officielle GS1 est gratuite. Un trou vide signale ici l'absence de marché, pas une opportunité.
Revenu plausible : 1 % de 3 users = 0 ; même 1 % de 2 000 (hypothèse haute, hors données) = 20 payants = 60-100 €/mois brut.
Confiance : med-high sur "pas de demande extension", low sur le plafond théorique.

## Conclusion
Aucune des deux niches ne justifie d'heures de Baptiste maintenant. Le plafond observé (~2 000 users, gratuit) donne au mieux 60-100 € brut/mois, sous le seuil de +1 000 €/mois et sous la valeur d'une piste déjà scorée. Si une extension est tentée plus tard : (a) prototype 0 € déjà couvert par ParcelTracking gratuit, donc l'angle devrait être le B2B FR (Colissimo, Chronopost, DPD, GLS, Mondial Relay) non vérifié ici.
Limites : pas de recherche Reddit/forums FR logistique directe (outil de recherche ne remonte pas Reddit), pas de données de revenu d'extensions concurrentes, avis CWS non paginés.
