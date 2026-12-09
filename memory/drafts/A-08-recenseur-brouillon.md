# Brouillon A-08 — agent recenseur 2027 (à envoyer le 09/12 07:30 si A-07 est toujours sans réponse)

Question : Je te propose de candidater comme agent recenseur dans ta commune ou une commune voisine (collecte 21/01-fin février 2027, soirées et samedis, ~1 000-1 500 € bruts versés février-mars, aucune micro-entreprise). Tu candidates (lettre + CV, ~20 min, je rédige la lettre) ? oui/non

Reason : seule piste solide du pipeline qui rapporte ~1 000 € sans statut (Saint-Prix 95 : forfait 1 500 € bruts ; Paris : collecte 21/01-27/02). C'est un emploi de vacataire municipal, cumulable avec un CDI si le total reste ≤ 48 h/semaine. Les candidatures ferment tôt (Montpellier le 04/12) : il faut agir avant mi-décembre. À vérifier avant envoi : la commune de Baptiste (inconnue), si la mission accepte un rythme soirée/samedi (Paris annonce « temps plein 5 semaines » : à éviter), et la date limite de dépôt.
Source : memory/drafts/recherche-hebdo-2026-12-06.json, piste agent-recenseur-2027 (27/45, evidenced).

## Vérifs du 06/12 (hebdo, résultats de recherche non ouverts : confiance low)
- Les dates limites varient selon la commune : Rennes le 23/11, Montpellier le 04/12, Sartrouville (78) le 31/12 (emploi-collectivites.fr). La fenêtre n'est donc pas fermée partout en IDF.
- Offres IDF repérées : Bobigny (93, choisirleservicepublic.gouv.fr réf. O093260915001455), Étampes (91, rdvemploipublic.fr, payé à l'adresse), Sartrouville (78), Paris (temps plein : exclu).
- Rémunération libre par commune : forfait (Saint-Prix 1 500 € bruts) ou à la feuille (Épinay-sur-Orge 2025 : 0,60 €/feuille, ce qui ferait moins). Annoncer à Baptiste une fourchette basse (~600-1 500 €), pas 1 500 €.
- Pour l'envoi : remplacer « ta commune » par une étape concrète : chercher « agent recenseur » sur choisirleservicepublic.gouv.fr + le site de sa mairie, me dire la commune et la date limite ; je rédige la lettre.

## Vérifs du 07/12 (pages ouvertes, `benchmarks/agent-recenseur-2027-idf.md`)
- Ouvertes, confiance high : **Sartrouville (78) limite 31/12, soirs + samedis demandés** (CV + lettre PDF) ; Pringy (77) limite 22/01 mais 20-25 h/sem + véhicule → exclu (dépasse 48 h avec un CDI 35 h).
- À appeler : Saint-Prix (95, forfait 1 500 € bruts), Le Plessis-Bouchard (95), Paris par arrondissement. Closes : Bobigny, Étampes, Viarmes, Andilly, Saint-Cyr, Paris 9e/19e.
- Cumul CDI : autorisé si ≤ 48 h/sem et 10 h/jour tous emplois confondus (service-public F1945). Risque réel : une collecte de ~15 h/sem + CDI 35 h = 50 h. Le dire dans la question.
- Fenêtre en train de se fermer : la plupart des communes ont clos fin nov./début déc. Si A-07 reste muette, envoyer A-08 le 09/12 comme prévu, avec l'étape « cherche ta mairie + Sartrouville si voisine ».

## Prêt au 08/12
- **Lettre modèle écrite et critiquée** : `memory/drafts/lettre-agent-recenseur-2027.md` (critique 4/4/4/4/4 en passe 2, retouches mineures passe 3). Baptiste n'a qu'à remplir nom/adresse + 2 faits réels (≈10 min avec le CV).
- Ajout chercheur 08/12 : Alfortville (94) en ligne sans date limite (med, appeler avant) ; Saint-Brice (95) ouverte au 18/12 mais temps complet → exclue ; rien d'ouvert dans le 92 et le 93.
- Envoi 09/12 : est_minutes ~25 (recherche mairie 5 min + lettre/CV 10 min + dépôt 10 min). Mentionner la règle CDI + mission ≤ 48 h/sem et la vérif du contrat (exclusivité).

## Envoyé le 09/12 07:40 (A-08). T-09 à créer dès le oui
- title : Candidature agent recenseur 2027 (~25 min) ; purpose : piste agent-recenseur-2027, revenu sans statut fév.-mars ; blocks : pipeline-agent-recenseur.
- steps : (1) choisirleservicepublic.gouv.fr + site de ta mairie, recherche « agent recenseur » : ouverte ? date limite ? Sinon Sartrouville (lien emploi-collectivites.fr réf. 116537, limite 31/12). (2) Remplis `lettre-agent-recenseur-2027.md` (nom, adresse, 1 fait logistique chiffré, 1 phrase sur le quartier), export PDF avec ton CV. (3) Dépose (bouton Postuler) et réponds « envoyé + commune ».
- deliverable : « envoyé » + nom de la commune + date limite. Sartrouville demande aussi de la journée : la lettre dit soirs + samedis, c'est assumé.
