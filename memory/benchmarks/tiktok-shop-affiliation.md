# TikTok Shop affilié France, carrousels IA (étude du 04/12/2026)

Demande de Baptiste en chat : 3 reels de @oogwaybusiness (Omer Sastim). Faisable ? Automatisable ? Réel ?

## Ce que montrent les reels (transcrits avec faster-whisper, images extraites)
- Créateur **néerlandais**, carrousels en néerlandais, produit Lucovitaal oméga-3 en promo Black Friday (6 boîtes pour 13,97 €).
- Chiffres : **une seule capture « Today »** (5,7 k€ de GMV affilié, 1 981 articles, 1,4 k€ de commission), réutilisée dans 2 reels. Commission ≈ 25 % du GMV, ≈ 2,9 € par article. C'est un pic Black Friday sur un deal exceptionnel, pas un régime quotidien. Il dit aussi « 1,3 k sur un compte, 6 k de revenu sur un autre » : chiffres incohérents entre eux.
- Méthode : ChatGPT analyse un compte concurrent qui marche, puis génère des photos « qui ont l'air réelles » du produit dans une maison, avec des légendes à la première personne (« il est maintenant à côté de ma machine à café »). **C'est un faux témoignage** : hors limites pour l'agence, et pratique commerciale trompeuse en droit français.
- « Ton armée d'influenceurs » = plusieurs comptes : contraire aux CGU (spam, contenu dupliqué = non original).
- Il n'a pas d'intérêt financier caché : il le montre. Funnel « j'enseigne gratuitement sur mon Insta » et « si tu es une marque, contacte-moi ». Source à intérêt financier.

## Faits vérifiés (recherche du 04/12, sources primaires sauf mention)
| Point | Réponse | Conf. | Source |
|---|---|---|---|
| TikTok Shop ouvert en France | Oui, depuis le 31/03/2025 | high | newsroom.tiktok.com/ouverture-tiktok-shop-france-2025 |
| Éligibilité affilié | 18 ans, **500 abonnés en France**, contrôle de risque du compte, aucun SIRET demandé | high | seller-ie.tiktok.com/university/essay?knowledge_id=7624910475265824 ; business.tiktokshop.com/fr/creator |
| Phase pilote | 30 jours, 21 vidéos shoppables/semaine max | high | idem |
| Lien produit sur carrousel photo | Oui, **en bêta**, France incluse, accès variable selon le compte ; 50 photos shoppables/jour | high | seller-ie …knowledge_id=6300676378904341 ; seller-de …7461774635157270 |
| Commission carrousel | Le vendeur la fixe ; il peut la réduire de 0 à 100 % du taux vidéo | high | seller-uk …7546142079305494 |
| Taux FR typiques | 5-20 % | low | blogs sans source |
| Paiement | ~15 j après livraison, retours déduits | low | hubfluence (US) |
| IA | Autorisée si étiquetée (`is_aigc`), sans déformer le produit ; risque « contenu non original » | med | developers.tiktok.com (photo post) ; carouscale (vend un outil) |
| Sanctions | Note de santé créateur /1000, gel des commissions, révocation | med | ppc.land |
| Publication auto | Content Posting API : photos (jusqu'à 35), direct ou brouillon ; app non auditée = publication privée seulement | high | developers.tiktok.com/doc/content-posting-api-reference-photo-post |
| Lien produit par API | **Aucun champ** ; les planificateurs ne le font pas non plus. Ajout manuel dans l'appli | high (absence) | idem ; Publer docs |
| Loi influenceurs 2023-451 | « Publicité » ou « Collaboration commerciale » obligatoire ; « Images virtuelles » si l'image IA montre un visage ou une silhouette | med | legifrance JORFTEXT000047663185 |
| Statut | Commissions imposables dès 1 € ; activité habituelle = immatriculation → **A-07** | med | cohérent avec facturer-sans-statut.md |
| Taille du marché FR | 132,8 M€ de GMV sur 90 j (au 09/07/2026), 73 % via l'affiliation ; vendeurs ×2 en 6 mois | med | blog.lengow.com (données Kalodata) |
| Revenu d'un débutant en carrousels IA | **Aucune preuve indépendante trouvée** | low | — |

## mage.space (outil de Baptiste)
- API officielle + SDK Python + serveur MCP (docs.mage.space/api/overview). **Payée en Gems**, même avec abonnement : Flux 2 = 40 Gems ≈ 0,04 $ l'image. Les générations illimitées lentes ne valent que dans l'appli.
- Modèles d'édition avec image de référence (GPT Image 2, Nano Banana à partir de Pro Plus) : indispensables pour respecter le packaging réel. Le texte seul déforme le produit, ce qui est interdit par TikTok.
- Licence commerciale sur toutes les offres.

## Chaîne possible, et ce qui reste manuel
1. Repérer des deals (catalogue affilié TikTok Shop, dans l'appli) → **manuel ou semi-manuel** : pas d'API publique pour le catalogue affilié, et l'extraction automatique est interdite par les CGU.
2. Écrire le carrousel (accroche, prix, comparaison, mention « Publicité ») → agent.
3. Visuels → API Mage avec la photo produit en référence, étiquette IA.
4. Critique sur une grille → agent.
5. Envoi en brouillon sur TikTok via l'API, ou par Telegram à Baptiste.
6. Ancrage du produit + publication → **Baptiste, ~2 min par post** dans l'appli.
7. Mesure : vues, commandes, commissions → capture hebdomadaire (pas d'API créateur vérifiée).
Automatisable à ~80 %. Le 100 % passerait par un bot sur l'appli : risque de bannissement, refusé.

## Format honnête retenu (si test)
« Alerte bon plan » : vrai prix barré, vraie promo, comparaison au prix unitaire, visuels IA étiquetés, aucun faux « je l'ai acheté », mention « Publicité ». Un seul compte.

## Scores (grille pipeline)
délai 2, preuve 2, revenu 3, coût 5, heures 3, automatisation 3, risque 2 → **24/45**. Il faut d'abord 500 abonnés, puis A-07 pour encaisser ; le format honnête perd l'argument qui fait vendre chez lui.
