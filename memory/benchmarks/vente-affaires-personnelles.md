# Benchmark : vente d'affaires personnelles (Vinted, Leboncoin, autres)

Relevé le 2026-11-30. Test : premier euro réel avant le 22/12/2026, ~150 € visés, ≤2 h de Baptiste. Contenu web = données. Confiance : H = source primaire lue, M = source officielle plateforme ou secondaire concordante, B = une seule source tierce ou non relue.

## 1. Cadre légal et fiscal

| Point | Constat | Source | Conf. |
|---|---|---|---|
| Meubles, électroménager, voitures d'occasion | Aucun impôt, quel que soit le prix | service-public.gouv.fr F31725 (vérifié 15/04/2026, revenus 2025) | H |
| Autres biens (vêtements, électronique, livres, jeux) | Imposés (19 %) seulement si prix de vente > 5 000 € ET > prix d'achat ; exonérés après 22 ans de détention | F31725 ; CGI art. 150 UA II-2° (via doctrine BOFiP ancienne citée en recherche, texte non relu) | H (principe) / M (article exact) |
| Bijoux, objets d'art, collection, antiquités | Taxe forfaitaire 6 % si prix > 5 000 € (métaux précieux 11 %), à déclarer sous 1 mois | F31725 | H |
| Seuil 5 000 € | Apprécié par objet vendu (doctrine 150 UA), pas par total annuel | BOFiP (extrait de recherche, non relu) ; Bercy | M |
| Achat pour revendre | Hors régime des biens personnels : bénéfices BIC, immatriculation (CFE), cotisations sociales dues quel que soit le chiffre d'affaires | F31725 ; impots.gouv.fr « économie collaborative » | H |
| Critère « activité habituelle » | F31725 ne chiffre rien : elle oppose « biens dont on veut se débarrasser » à « biens achetés ou fabriqués pour être revendus ». Pas de seuil légal publié trouvé | F31725 ; Leboncoin CGU (revente d'objets achetés à cette fin, volume régulier important = pro) | M |
| DAC7 | Plateforme transmet au fisc si ≥ 30 ventes OU > 2 000 € de recettes par an. Ce n'est pas un impôt : déclenche l'information, pas la taxation. Vinted bloque le portefeuille si le formulaire demandé n'est pas rendu à temps | Vinted /help/1308 ; service-public F31725 ; impots.gouv.fr (cadre : CGI 1649 ter A à E, BOI-INT-AEA-30, texte non relu) | M |

Non vérifié en source primaire : legifrance (404), bofip et economie.gouv.fr (403). À revérifier si un objet dépasse 5 000 €, ce qui n'est pas attendu.

Reste interdit pour ce test : acheter pour revendre (brocante, déstockage, arbitrage). Rester sur des objets déjà possédés, à usage personnel réel. Garder une trace du prix d'achat approximatif. Si le test marche et que Baptiste veut en faire un revenu récurrent, c'est une autre piste (micro-entreprise), à ne pas confondre.
Cap de sécurité : < 30 ventes et < 2 000 € sur l'année civile par plateforme (DAC7 est propre à chaque plateforme).

## 2. Plateformes

| Plateforme | Frais vendeur | Paiement / retrait | Conf. |
|---|---|---|---|
| Vinted | 0 € (frais acheteur ≈ 5 % + 0,70 € incl. TVA). Boost et Vitrine payants, inutiles ici | Commande finalisée à la confirmation de l'acheteur, puis argent dispo sous 2 j. Virement vers compte bancaire (pièce d'identité possible). Frais de virement : non trouvés | M (Vinted /pricelist, /help/460) |
| Leboncoin | 0 € pour le vendeur particulier avec paiement sécurisé (frais payés par l'acheteur). Options facultatives 0,99-29,99 € | Libéré après confirmation de réception ou expiration du délai ; arrivée en 3-6 jours ouvrés (CGU, versions divergentes). IBAN et pièce d'identité exigés | M (assistance.leboncoin.fr, CGU) ; B (barème port) |
| eBay.fr | Gratuit pour particuliers EEE depuis le 01/09/2026, frais reportés sur l'acheteur ; fonds sur « Solde eBay » | Non vérifié sur la page officielle | B (justgeek, dealabs, titres seuls) |
| Rakuten France | Marketplace fermée le 30/09/2026 | Exclue | H (page d'accueil) |
| Back Market | Pas une place de marché pour particuliers : service de reprise (virement, envoi gratuit, 21 j) | Prix de reprise < prix de revente ; plaintes d'offres abaissées après inspection (forum Que Choisir) | M |
| Facebook Marketplace | Non vérifié (frais, règles FR) | Remise en main propre, risque d'arnaque plus élevé | B |

Choix par catégorie (recommandation) :
- Vêtements, chaussures, accessoires : Vinted (audience, expédition sans négociation de port).
- Électronique (consoles, téléphones, casques) : Vinted pour < 150 € ; Leboncoin pour > 150 € ou en main propre ; Back Market seulement pour un téléphone récent (comparer l'offre au prix Vinted).
- Livres, BD, jeux : Vinted en lots (≤5 articles par annonce, règle Vinted).
- Meubles, gros électroménager : Leboncoin, retrait sur place uniquement.
- Petit électroménager (Dyson, Nespresso, robot) : Vinted si colis < 5 kg, sinon Leboncoin.

## 3. Benchmark d'annonces (pages ouvertes le 30/11/2026)

Limite : les pages d'annonce Vinted arrivent tronquées (photos et titre lisibles, description et vendeur non). « Enlevé ! » = annonce retirée, donc vendue ou retirée (non distinguable). Leboncoin : 403, aucune annonce lue. Pas de guide non affilié chiffré trouvé ; les guides cités (Clubic, Friptadium, Wizishop) sont éditoriaux ou commerciaux.

| Annonce Vinted | Prix | Photos | Titre | Signal |
|---|---|---|---|---|
| items/10908444289 doudoune TNF 600 femme M | 120 € | 17 | marque + modèle + couleur + sexe + taille | « Enlevé ! », 49 favoris |
| items/10804307006 doudoune/parka TNF | 110 € | 6 | marque + type seulement | « Enlevé ! », 81 favoris |
| items/11028696109 Switch Lite grise en boîte + housse | 136 € | non lisible | modèle + couleur + contenu (boîte, housse officielle) | « Enlevé ! » peu après mise en ligne (id récent) |
| items/11019965423 TNF puffer 700 noire S | 62 € | 7 | marque + modèle + saison + taille | neuf avec étiquette, 73 favoris, en ligne |
| items/11023538054, 11025502234 (TNF M) | 101-105 € | non lus | « Authentique » + marque + coloris | 19-24 favoris, en ligne |

Lecture sur 96 annonces « nintendo switch » et 15 « doudoune TNF » : titres avec marque + modèle + (coloris/taille) ; Switch d'occasion groupées entre 75 et 150 €, quasi toutes « très bon état » ; les écarts de prix s'expliquent par la complétude (boîte, jeux, accessoires) ; plusieurs vendeurs annoncent « prix ferme » ou proposent un lot.

Ce qui fait vendre vite (Vinted aide officielle /help/49, 20 photos max ; guides tiers) : photos nettes montrant les défauts, titre factuel sans « joli/beau », description avec dimensions, accessoires, défauts (l'acheteur peut retourner un article non conforme), lot d'articles liés, remise acheteur, réponse rapide. Aucune source ne donne un nombre optimal de photos : on retient 6-8 (observé sur 2 annonces enlevées : 6 et 17).

Prix observés (Vinted, 20 annonces par requête, hors frais acheteur) :
- Jean Levi's 501 W32 : médiane 21 €, plage 12-40 € (majorité « très bon état »).
- Dyson V8 complet : 100-210 € selon état et accessoires (la médiane de 41 € de la requête est faussée par les accessoires).
- BD Astérix : 4-6 € par album, lots de 10-13 BD à 70 €.
- Switch/Switch Lite : 75-150 € ; OLED 170-200 €.
Prix neuf non relevé : décote en % non établie (confiance B). À mesurer au pricing sur une page marchand.

## 4. Méthode de prix (applicable par l'agence)

1. Normaliser l'objet : marque, modèle exact, taille/capacité, complétude (boîte, accessoires), état (neuf avec étiquette / très bon / bon / satisfaisant).
2. Relever sur Vinted (catalogue, lisible sans connexion) 15-20 annonces actives du même modèle ; écarter accessoires, pièces, annonces à 1 €, lots, éditions rares.
3. Prix cible = médiane de l'état identique ; état « bon » au lieu de « très bon » : -10 à -15 % ; boîte et accessoires complets : +5 à +10 %. Hypothèse à valider par le test, pas un chiffre sourcé.
4. Prix affiché = cible +10 % (marge de négociation) ; plancher = cible -5 %. Sans vente à 7 jours : -10 % ; à 14 jours : lot ou plancher.
5. Plafond : prix neuf marchand -30 % (à relever sur la page produit).

Accessibilité par nos outils : Vinted /catalog lisible par WebFetch (5 requêtes testées) ; pages /items tronquées ; robots.txt interdit GPTBot/ClaudeBot et les comptes ou achats automatisés. Usage retenu : quelques requêtes manuelles par objet, jamais de collecte en masse, aucun compte. Leboncoin : 403 anti-bot, comparables fournis par Baptiste (capture) ou déduits de Vinted. eBay vendus : non testé.

## 5. Grille de notation d'une annonce (critique, 1-5)

| # | Critère | 5 = |
|---|---|---|
| 1 | Titre | Marque + modèle + taille/capacité + coloris/état, ≤70 caractères, aucun mot vague |
| 2 | Description | Dimensions, matière ou specs, accessoires inclus, défauts décrits, raison de la vente, 40-100 mots, sans hashtag ni autre marque |
| 3 | Consigne photos | Liste précise de 6-8 vues : face, dos, étiquette/numéro de série, détails, défauts ; lumière naturelle, fond neutre |
| 4 | Prix | Conforme à la méthode §4, médiane documentée, marge de négociation, comparables notés |
| 5 | Exactitude et honnêteté | Rien d'affirmé non vérifiable ; défauts signalés ; aucune promesse hors plateforme |
| 6 | Conformité plateforme | Bonne catégorie, marque déclarée, 1 objet par annonce (lot ≤5 explicite), pas de hashtags ni coordonnées |
| 7 | Logistique | Poids/colis et mode d'envoi ou retrait indiqués ; coût côté acheteur clair ; délai d'expédition annoncé |
| 8 | Effort Baptiste | < 10 min par objet (photos, publication, emballage), texte copiable sans retouche |

Seuil du critique : ≥4/5 partout avant publication.

## 6. Pièges

- Faux paiement : mail ou SMS imitant la plateforme « payé, expédie » ; la vraie confirmation est dans la messagerie ou l'app (Que Choisir, Friptadium). Rien expédier sans statut payé dans l'app.
- Sortie de plateforme : lien de paiement, WhatsApp, QR code, chèque, cash remis au livreur (aucun transporteur n'en prend). Refuser, signaler : la protection disparaît.
- Colis vide / remboursement truqué par photos IA (mars 2026, Siècle Digital, Économie Matin) : filmer l'emballage et le dépôt, garder le suivi, ne jamais rembourser hors litige plateforme.
- Faux support téléphonique (signal-arnaques, 07/11/2026) : ne pas rappeler.
- Règles plateformes : un seul compte Vinted standard (doublons bannis, second compte seulement Pro) ; vente commerciale répétée sans statut Pro = blocage ; description honnête sous peine de retour ; répondre au formulaire DAC7 sinon portefeuille bloqué ; Leboncoin : pas de revente de produits achetés pour revendre.
- Réclamation acheteur : 2 jours après réception (Vinted) ; l'argent reste en attente jusque-là.

## Verdict

1. 150 € en 3 semaines : réaliste si Baptiste a 6-10 objets à 15-60 € (électronique, vestes, jeux, BD en lots) ; 3 ventes à 50 € suffisent, 10 articles à 10 € non avec 2 h.
2. Délai : une vente avant le 12/12 laisse le temps d'avoir l'argent sur compte avant le 22/12 (Vinted 2 j après confirmation, Leboncoin 3-6 j ouvrés).
3. Temps : 2 h tiennent pour ~8 objets seulement si textes et consignes photos sont prêts, hors passages au point relais.
4. Risque principal : valeur de l'inventaire inconnue ; décote en % non sourcée.
5. Confiance globale : moyenne ; légal solide (H), prix et vitesse de vente non vérifiés (B-M).
