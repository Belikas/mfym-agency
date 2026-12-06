# État de l'agence — mis à jour le 05/12/2026 07:45 (quotidien)

Baptiste n'a rien répondu depuis le 22/11 alors que le digest part bien chaque soir (MFYM-digest, code 0 ; bot vérifié actif le 27/11, PC redémarré à 07:29). Ne pas relancer : le digest liste déjà A-04, A-05, A-07, T-06 et T-07. bot_offset inchangé depuis le 22/11 = aucune mise à jour reçue, silence réel. **30/11 : règle des 7 jours appliquée → exp-06 vente d'affaires lancé, T-08 envoyée** (seule demande nouvelle : de l'argent avant Noël, sans question juridique).

**04/12 08:00 : Baptiste a répondu en chat** (étude TikTok Shop affilié, voir `benchmarks/tiktok-shop-affiliation.md`, piste 24/45). Test « 500 abonnés » proposé, réponse attendue. **05/12** : reel cartes de Noël numériques étudié (`benchmarks/produits-numeriques-cartes-noel.md`, piste cartes-voeux-numeriques-fr 26/45).

## Chiffres
- Revenu net novembre (clos) : 0 €. Décembre : 0 € / objectif 1 000 €/mois. Dépenses : 0 € / 60 €.
- Premier euro visé : avant le 22/12/2026.
- **Date cible 1 000 €/mois : 30/04/2027** (repoussée le 29/11 : 7 jours de blocage sur A-07). Revue chaque dimanche.

## Le blocage est réel, mais il se lève pour 0 € (24/11)
Tout vérifié en source primaire aujourd'hui. Les 3 voies de contournement sont fermées, la micro-entreprise est la seule porte — et elle est quasi gratuite.
- **Aucune exonération pour vente occasionnelle** : pas de seuil chiffré, critère qualitatif (« profession habituelle », C. com. L121-1). Les chiffres qui circulent sont d'une autre nature : 305 € = seuil d'imposition, 2 000 €/30 transactions = dispense de *reporting* de la plateforme. Défaut d'immatriculation au RNE = délit, 7 500 € (L123-38-1), requalifiable en travail dissimulé (3 ans / 45 000 €, redressement +35 %).
- **ComeUp autorise un vendeur particulier sans statut** (CGU art. 7.12.1, FAQ « aucun statut n'est imposé ») et édite le document de vente à sa place. Mais c'est la barrière de la **plateforme**, pas celle de la loi — ne pas reconfondre les deux.
- **Codeur.com** : CGU exigent un statut → parkée. **CAE** (Coopaname, Oxalis, Smart) : fermée, le CAPE exclut les salariés à temps plein. **Portage salarial** : minimum conventionnel ~2 800-3 400 €/mois → inutilisable.
- **Micro-entreprise, vrai coût** : création gratuite (guichet INPI), **0 € de cotisations à CA nul** (déclaration « néant » obligatoire, 60,10 € par oubli), CFE exonérée 1re année puis si CA N-2 > 5 000 €, cumul CDI autorisé, paie et couverture santé inchangées, fermeture 30 jours. Baptiste n'a jamais refusé : « on la crée quand ce sera indispensable » — c'est maintenant. → **A-07**.
- **Droits d'auteur exclus de la micro-entreprise par la loi** (high) : redevances KDP/Gumroad = régime artiste-auteur BNC, auto-édition couverte. Un SIRET d'artiste-auteur resterait nécessaire (med, pages URSSAF inaccessibles). Sujet séparé, à poser après T-07.
- Détails : `memory/benchmarks/facturer-sans-statut.md`, `statut-artiste-auteur.md`, `canaux-hors-reddit-exp03.md`.

## Revue hebdo 29/11
- Pipeline : 67 pistes (+32, 12 catégories, 8 types de sources, 12 nouvelles evidenced). Fusion : `python scripts/merge_research.py <fichier>` (sans doublons, recalcule tous les totaux /45). Détail : `memory/drafts/recherche-hebdo-2026-11-29.json`.
- Constat : les pistes à revenu réel (missions React/TS Free-Work ~800 €, dashboards Power BI logistique ~700 €, sites vitrines artisans ~600 €) exigent toutes la micro-entreprise → A-07 reste LA décision. Les pistes sans statut sont petites ou one-off.
- Candidat « premier euro » sans A-07 : vente d'affaires personnelles (34, ~150 € une fois, med). À proposer seulement quand Baptiste répond. Écartés pour l'instant : essais cliniques (29, santé + jours d'absence au CDI), figuration (28, jours de semaine), chambre meublée/Getaround/Vast.ai (dépendent de son logement, voiture, GPU — inconnus).
- Équipe : inchangée (4 agents, tous productifs ; le goulot est l'attente de Baptiste). Heures Baptiste : 0 h livrée du 23 au 29/11 vs 30 h.

## Priorités
1. **exp-02 ComeUp** — la mieux notée (30/45, confiance high). Bloque uniquement sur **A-07** (micro-entreprise). Vidéos faites par l'agence (`livrables/comeup/videos/`, `scripts/record_demos.py`, T-04 annulée). **Critique passe 4 fiches+vidéos (26/11)** : S3 publiable ; S1 et S2 corrigées puis passe 5 : tout à 4. **Les 3 fiches + vidéos sont prêtes à publier** dès le oui à A-07 (seul point à confirmer ce jour-là : le délai « sous 48 h ouvrées »).
2. **exp-03 Gumroad logistique** — publiable techniquement depuis le 23/11 (FR + EN, critique `publiable=true`). Diffusion prête : post pour community.n8n.io (« Help me Build my Workflow ») validé par le critique en 3 passes le 24/11 (`memory/drafts/post-n8n-community-exp03.md`). Bloque sur **A-04** et la création par Baptiste d'un compte community.n8n.io (gratuit). T-06 (règles Reddit) devenu secondaire. Plan de mesure : le seuil (≥30 inscrits) n'est pas mesurable sans une capture hebdo du tableau de bord Gumroad → à greffer sur T-02 le jour de la publication.
3. **exp-04 primes bancaires** — bloqué sur A-05. One-off qui finance le budget, pas une route vers l'objectif.
4. exp-01 clipping : remesuré 24/11 (111 clips, plafond ~39 €, inchangé). 0 € et 0 h jusqu'au 06/12.

## Tests (2 running, 3 bloqués, 1 prêt) — au 30/11
| id | statut | kill date | bloqué par |
|---|---|---|---|
| exp-01-clipping-mesure | running (plafonné ~39 €) | 06/12 | T-02 (euros payés) |
| exp-06-vente-affaires | running (lancé 30/11) | 21/12 | T-08 (photos des objets) |
| exp-02-comeup-gigs | blocked (prêt à publier) | 20/12 | A-07 |
| exp-03-skills-gumroad | blocked (prêt à publier) | 20/12 | A-04 + compte community.n8n.io |
| exp-04-primes-bancaires | blocked | 31/01 | A-05 |
| exp-05-cashback | ready (repli) | 30/12 | non envoyé |
- **exp-06** (34/45, meilleur total `scored` depuis l'hebdo) : Baptiste photographie 6-10 objets ≥15 €, l'agence rédige annonces + prix, critique sur la grille de `benchmarks/vente-affaires-personnelles.md` (8 critères, ≥4/5) avant envoi. Non imposable (service-public F31725), 0 frais vendeur Vinted/Leboncoin. Interdit : acheter pour revendre. **robots.txt Vinted interdit ClaudeBot → aucune collecte de prix sur Vinted** ; prix estimés ailleurs, vérifiés par Baptiste dans l'appli. Une vente avant le 12/12 pour être payé avant le 22/12. À réception des photos (inbox type photo) : rédacteur → critique → tâche T-09 « publier » groupée.
- Repli si exp-06 meurt : shopmium-quoty-odr **rétrogradée 29/45 le 05/12** (confiance low, ~8 €/mois, Quoty probablement fermée ; `benchmarks/shopmium-quoty-odr.md`, brouillon `drafts/exp-07-...json`). Repli faible : à re-trancher à l'hebdo 06/12 face aux autres 29-31 `scored`. Extension Chrome parquée le 29/11.
- exp-01 : décision au 06/12 (sans T-02, tuer sur le plafond mesuré ~41 $). 05/12 : 129 clips, aucun nouveau depuis le 29/11.
- **Hebdo 06/12** : 2 semaines de silence Telegram → revoir la façon de solliciter Baptiste (une seule demande à la fois ?) et la date cible. Indice : il a répondu en chat le 04/12, pas sur Telegram.

## En attente de Baptiste (3 approbations + 5 tâches dont T-02 hebdo)
- **A-07** (24/11) : créer la micro-entreprise maintenant. 0 €. Débloque exp-02, Google Business Profile, Codeur.com d'un coup.
- **A-04** (23/11) : publier la version gratuite d'exp-03 sur Gumroad. 0 €. Pas-à-pas prêt : `memory/drafts/pas-a-pas-A-04-gumroad.md`.
- **A-05** (23/11) : ouvrir un compte Fortuneo (FTNSEA, 250 €). Pas-à-pas prêt : `memory/drafts/pas-a-pas-A-05-fortuneo.md`.
- **T-07** (12 min) : inventaire des romans KDP/Gumroad et du compte manga+Patreon — ils ne sont dans aucune des 35 pistes, donc invisibles.
- T-06 (8 min) : règles Reddit + ancienneté du compte. **Secondaire** depuis qu'un canal hors Reddit existe.
- T-02 (5 min, hebdo) : capture des gains Whop. T-01 : place de parking oui/non (1 min).
- **T-08** (40 min, 30/11) : photos de 6-10 objets à vendre (exp-06).
- Total ouvert : ~1,2 h.

## Technique
- Runs : MFYM-quotidien 07:30 (opus) / 13:00 / 19:00 (sonnet, **sautés `skipped_idle` si `scripts/nothing_new.py` ne trouve rien depuis le 03/12**), hebdo dim. 10:00, digest 20:30, backup 03:00, heartbeat 5 min. Tâches en S4U.
- **Revue hebdo du 22/11 perdue** (verrou pris → skip). Corrigé 25/11 dans `run.ps1` : l'hebdo attend jusqu'à 30 min le verrou et raccourcit son timeout d'autant. Hebdo du 29/11 passée (ok, 9,5 min) mais sans conflit de verrou : attente non encore testée en vrai.
- Appels `claude -p` des démos S2/S3 pollués par hooks/CLAUDE.md quand lancés depuis le projet : `record_demos.py` contourne (`--setting-sources ""` dans une copie). `llm.py` des démos non corrigé.
- **À faire en session surveillée** : ajouter à `.claude/agents/chercheur.md` « si tu délègues, c'est en avant-plan ; un livrable annoncé mais non écrit ne compte pas » — l'édition de `.claude/` est refusée aux runs. Le chercheur s'est arrêté 3 fois en attendant ses sous-agents aujourd'hui.
- Lanceur `scripts/run.ps1` (verrou, timeout, quota/auth, alertes). Garde-fou `.claude/hooks/guard.py`. Activité `.claude/hooks/activity.py`.
- Bot `scripts/bot.py` (service ; depuis 02/12 une pièce jointe dont le téléchargement échoue reste dans l'inbox avec `file_id` + `download_error` : la re-télécharger via getFile), envoi `scripts/tg.py`, maintenance `scripts/maint.py`. Le bot n'envoie que ce qui a `telegram_message_id` vide : modifier une tâche déjà envoyée ne la renvoie pas.
- Digest : ligne « Priorité » si une approbation en attente a `digest_label` (A-07 depuis le 29/11). Exclut désormais les approbations déjà traitées et liste les identifiants.
- Mesure exp-01 : `python scripts/clipping_stats.py` (29/11 : 129 clips, 42 020 vues, plafond ~39 €, 0 approuvé).
- Dashboard : `dashboard/` (port 8700, téléphone https://desktop-ava6s00.tailf6027f.ts.net:8445).
- Appels claude hors lanceur : `python scripts/with_token.py <cmd>`. Version Claude Code figée : 2.1.278 (DISABLE_AUTOUPDATER=1).
- Reddit bloque les outils web de l'agence (domaine entier) ; urssaf.fr, impots.gouv.fr, inpi.fr et hellobank.fr aussi (anti-bot) — passer par service-public.gouv.fr ou par Baptiste.
