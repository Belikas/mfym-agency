# Journal des décisions

> Entrées antérieures au 27/11/2026 : `memory/archives/journal-2026-11.md`.

## 2026-11-27 — Test suivant préparé (règle des 7 jours du 30/11)
- Re-notation par le chercheur des 3 pistes à 28 : les anciens scores ignoraient la micro-entreprise et la fin des paiements Chrome Web Store. cashback 26, notion-templates-fr 23, chrome-extension-niche 23 (confiance low).
- Correction directeur : la règle prend le meilleur total parmi toutes les pistes `scored`. À 27 : superprof-code, n8n-productized (micro-entreprise requise) et prolific (non). Proposition pour le 30/11 : prolific, cashback en repli. Leçon : ne pas restreindre un départage aux ex aequo d'un ancien score.

## 2026-11-28 — Prolific déclassé, cashback proposé pour le 30/11
Prolific passe de 27 à 24 après vérification : liste d'attente, France non listée, statut fiscal non prouvé. Cashback (26, aucune micro-entreprise) devient le test suivant proposé. Leçon : une piste « sans A-07 » doit être vérifiée en source avant d'être proposée, sinon on retombe dans l'erreur de A-06.

## 2026-11-29 — Extension Chrome parquée, exp-05 prêt, digest priorisé
- Extension Chrome logistique : suivi de colis en masse saturé en gratuit, validateur GS1 sans demande (benchmarks/extension-chrome-logistique.md, med) → piste parquée.
- exp-05 cashback créé en `ready` sur eBuyClub (seuil 10 € bonus inclus) ; décision de lancement le 30/11, tâche pré-rédigée non envoyée.
- 7 jours sans réponse : le digest ne listait que des identifiants. Ajout d'une ligne « Priorité » (champ optionnel `digest_label` des approbations), posée sur A-07. Aucune nouvelle demande envoyée.

## 2026-11-29 — Revue hebdo (10:00)
- **Date cible 1 000 €/mois repoussée du 31/03/2027 au 30/04/2027.** Revenu novembre 0 €, 0 h de Baptiste livrée du 23 au 29/11, aucune réponse depuis le 22/11. Les 3 pistes les mieux notées attendent toutes A-07 : une semaine de blocage = au moins une semaine de retard sur la rampe. Premier euro avant le 22/12 maintenu mais à risque (seul exp-05 cashback et exp-01 ne dépendent pas d'A-07).
- **Équipe : aucune embauche, aucun licenciement.** Les 4 agents ont produit cette semaine (activité : atelier 1 005 événements, chercheur 839, critique 635, rédacteur 261). Le goulot n'est pas un manque de compétence mais l'attente de Baptiste ; un agent de plus n'y change rien. Seul défaut récurrent : le chercheur s'arrête en attendant ses sous-agents (3 fois le 28/11) → consigne « ne délègue pas en arrière-plan » mise dans chaque brief en attendant l'édition de `chercheur.md` en session surveillée.
- Correction : les totaux du pipeline sont sur 45 (2×délai + 2×preuve + 5 critères), pas sur 35 comme écrit dans state.md depuis le 22/11.
- Journal : aucune entrée de plus d'un mois, rien à archiver.

## 2026-11-30 — Run quotidien 07:30 : règle des 7 jours, exp-06 lancé
- exp-03/exp-04 bloqués depuis le 23/11 → test suivant. La règle prend le meilleur total `scored` : depuis l'hebdo du 29/11 c'est vente-affaires-personnelles (34), pas cashback (26) préparé avant. exp-06 lancé (kill 21/12, seuil 150 €, <30 € = tuer), T-08 envoyée (photos, 40 min). Leçon : re-vérifier la règle après chaque re-notation du pipeline, un test « prêt » n'est pas forcément le suivant.
- Exception assumée à « pas de nouvelle demande tant que Baptiste est muet » : T-08 est la seule demande qui lui rapporte de l'argent avant Noël sans question juridique ; elle sert aussi à tester si c'est la nature des demandes (statut, banque) qui bloque.
- exp-02/exp-03 passés en `blocked` (vrai état, rien depuis 6-7 jours) : 2 tests réellement en cours (exp-01, exp-06), tous deux à 0 €.
- robots.txt de Vinted interdit ClaudeBot : aucune collecte automatisée de prix sur Vinted.

## 2026-12-02 — Run quotidien 07:30 : bot, pièces jointes perdues en cas de coupure
- `scripts/bot.py` écrivait l'offset Telegram avant de traiter le message : un échec de `download()` (coupure réseau comme la nuit du 01/12) perdait la photo sans trace. Correctif : l'entrée inbox est toujours écrite, avec `file_id` et `download_error` si le téléchargement échoue. Pas de réordonnancement de l'offset (un message empoisonné bouclerait). Testé, bot redémarré. Leçon : vérifier la robustesse du chemin d'entrée avant d'attendre un livrable critique (T-08).

## 2026-12-03 — Run quotidien 07:30 : runs Sonnet sautés quand rien ne bouge
- 11 jours sans réponse de Baptiste ; les runs de 13:00 et 19:00 ne faisaient que constater « rien de nouveau » et consommaient le forfait Max qu'il partage. Décision : `scripts/run.ps1` appelle `scripts/nothing_new.py` avant les runs quotidiens non-opus ; s'il n'y a ni inbox non traitée, ni approbation répondue non traitée, ni kill date atteinte, ni case de kickoff ouverte, le run est journalisé `skipped_idle` et ne lance pas Claude. Le run opus de 07:30, l'hebdo et le digest tournent toujours. Une réponse Telegram (inbox non traitée) relance automatiquement le run suivant.
- exp-01 remesuré : 129 clips, plafond ~41 $ (~39 €), 0 gain enregistré. Décision au 06/12 inchangée.

## 2026-12-04 — Session interactive (Baptiste en chat)
- **Baptiste a réécrit** (chat, pas Telegram) : premier signe depuis le 22/11. Il a demandé une étude sur l'affiliation TikTok Shop en carrousels IA (3 reels de @oogwaybusiness), avec mage.space comme générateur.
- **Verdict** : réel et accessible en France (500 abonnés FR, pas de SIRET demandé par TikTok), automatisable à ~80 % ; le lien produit s'ajoute à la main (aucune API). Les chiffres du reel tiennent à une seule capture Black Friday, et sa méthode repose sur de faux témoignages et plusieurs comptes : hors limites. Piste `tiktok-shop-affilie-carrousels` notée 24/45 (low). Détail : `benchmarks/tiktok-shop-affiliation.md`.
- **Encaisser exige quand même A-07** (commissions = activité habituelle). Phase « 500 abonnés » possible à 0 € et sans statut → test proposé à Baptiste en chat.
- **Installs** : pip yt-dlp, faster-whisper (transcription des reels). faster-whisper : `av` installé trop récent (`metadata_errors`) → décoder via ffmpeg en PCM ; pas de cuBLAS 12 → `device="cpu"`.

## 2026-12-05 — Session interactive (Baptiste en chat)
- **Reel produits numériques (@digital.wealthhh, cartes de Noël numériques)** envoyé par Baptiste. Vérifié : le produit cartes est « indisponible » sur sa boutique Stan, la capture de 25 750 $ est le revenu *total* du compte, et la bio vend un PDF « Digital Blueprint » à 29 $ sur Gumroad. C'est un vendeur de méthode. Sa recette (template Canva retouché) frôle l'interdiction de revendre un modèle Canva tel quel. Ce qu'on garde : la saison française des vœux dure jusqu'à fin janvier → piste `cartes-voeux-numeriques-fr` (26/45, low). Détail : `benchmarks/produits-numeriques-cartes-noel.md`.

## 2026-12-06 — Run quotidien 07:30 : exp-01 clipping tué
- Kill date atteinte. T-02 jamais livrée, donc le seuil (≥15 € payés, ≥70 % approuvés) est invérifiable ; mesure directe : 129 clips, 42 020 vues, 0 approuvé, 0 € enregistré, plafond ~41 $ par quinzaine. Même atteint, il faudrait x30 de volume. Tué, T-02 annulée, piste `clipping-whop` passée en killed. SixShots peut continuer seul ; un euro Whop éventuel serait compté sans suivi actif.
- Pas de nouveau test : le meilleur total `scored` (primes 31, sites vitrines 31) bute sur le même blocage (A-05 / A-07). Une demande de plus à Baptiste aggraverait le silence. Proposition pour l'hebdo : `drafts/hebdo-2026-12-06-sollicitation.md`.

## 2026-12-06 — Revue hebdo (10:00)
- **Date cible 1 000 €/mois repoussée du 30/04 au 31/05/2027.** Revenu décembre 0 €, 0 h de Baptiste livrée du 30/11 au 06/12, A-07 sans réponse depuis 12 jours, exp-01 tué : aucune route récurrente en marche.
- **Une seule demande à la fois.** 14 jours de silence Telegram avec 7 demandes ouvertes ; en chat Baptiste revient, mais avec ses propres idées. Ouvert : A-07 + T-08. A-04/A-05 mises en sommeil (`acted_on` true, toujours `pending`, hors digest), T-01/T-06/T-07 annulées. Encadré en tête de state.md : en session chat, poser A-07 d'abord. Digest : le test `running` est maintenant listé en premier (`scripts/tg.py`).
- **Recherche large** : +32 pistes (14 catégories, 8 types de sources), pipeline 101, totaux recalculés. 25/32 exigent la micro-entreprise. Seule piste solide sans statut : agent-recenseur-2027 (27/45, ~1 500 € bruts fév.-mars) → A-08 préparée, envoi le 09/12 si A-07 reste muette (fenêtre de candidature avant mi-décembre). Exception assumée à la règle « une demande à la fois » : c'est la seule piste proche de l'objectif mensuel sans statut, et elle a une date limite.
- **Équipe : aucune embauche, aucun licenciement.** Chercheur productif (TikTok Shop, cartes de Noël, shopmium, recherche hebdo, 380 événements depuis le 29/11). Critique, rédacteur, atelier : 0 activité depuis le 26/11, faute de livrable débloqué ; leur dernier travail (fiches ComeUp, exp-03) est noté 4/5 et prêt. Agents à la demande, coût nul à l'arrêt : les licencier ne gagnerait rien. Aucun manque de compétence identifié ; le goulot reste Baptiste.
- Journal : aucune entrée de plus d'un mois, rien à archiver.

## 09/12/2026
- A-08 envoyée (agent recenseur 2027, 0 €, sans statut) comme décidé le 06/12 : A-07 muette depuis 15 jours. Priorité du digest passée d'A-07 à A-08 car fenêtre datée (31/12). Leçon : le bot envoie dans la minute qui suit l'écriture — relire une question AVANT de l'écrire dans approvals.json (nuance « journée » Sartrouville oubliée, reportée dans T-09).

## 10/12/2026 — site-vitrine-artisans re-notée 31 → 27
Benchmark (pages ouvertes) : ComeUp médiane ~330 € (leaders 186-421 avis), briefs Codeur 500-600 € avec 70-225 réponses chacun. Saturé à l'entrée de gamme ; 1 000 €/mois demanderait 3-4 sites/mois. exp-08 gardé en brouillon (démarchage direct + 3 démos), conditionné à A-07. Leçon : la note initiale reposait sur un baromètre d'agence (3 800 €) à intérêt financier.

## 2026-12-11
- Piste respondent-experts-b2b rétrogradée 27 → 25/45 (confiance low) après benchmark (`benchmarks/entretiens-experts-b2b.md`) : volume FR non prouvé, paiement surtout en cartes cadeaux, GLG exige l'accord écrit de l'employeur. Non lancée : aucune nouvelle demande à Baptiste tant que A-07/A-08/T-08 sont muettes.

## 13/12/2026 — A-05 remplacée par A-09, envoyée maintenant
Revérification : Fortuneo demande ~15 jours ouvrés pour ouvrir un compte, donc attendre le 20/12 pour reposer la question (plan de l'hebdo du 06/12) aurait fait rater l'offre. Exception assumée à la règle « une seule demande à la fois » : l'offre est datée, ne coûte rien et ne demande aucun statut. Repli BoursoBank 180 € (sans date) dans la même question, pour qu'un oui tardif serve encore.

## 13/12/2026 — Revue hebdo (10:00)
- **Date cible 1 000 €/mois repoussée du 31/05 au 30/06/2027.** Revenu décembre 0 €, 0 h de Baptiste livrée du 07 au 13/12 (3 approbations + 1 tâche ouvertes, ~1,75 h au total), silence Telegram depuis le 22/11 (dernier contact : chat du 05/12). Aucune route récurrente en marche ; le premier euro avant le 22/12 est désormais improbable (exp-06 sans photos à J+13).
- **Recherche large** : +30 pistes (14 catégories, 9 types de sources, 24 sans micro-entreprise sur demande explicite), pipeline 131. Fusion : `cours-domicile-salarie-acadomia-completude` → doublon de superprof-code (mis en update) ; `cae-entrepreneur-salarie`, `wms-reflex-consultant-logistique`, `nlnet-subventions-open-source` parkées à l'entrée. Aucune nouvelle piste > 30 ; meilleure : babysitting-cesu 30 (~350 €/mois, beaucoup d'heures).
- **Re-notation** : primes-bancaires 31 → 33 (sources officielles revérifiées), agent-recenseur 27 → 25, cartes-voeux 26 → 24, pere-noel 25 → 19 (fenêtres de décembre qui se ferment), portage-salarial 29 → 27, confiance low : contredit le constat du 24/11, puis 24 après vérification (`benchmarks/portage-salarial-cdi.md`) : le plancher est proratisé au jour (le motif d'écart du 24/11, « minimum 2 800-3 400 €/mois », était faux : plafond 2026 appliqué au lieu de la base 2017), cumul CDI licite, mais net ~45-55 % du CA contre ~75 % en micro-entreprise et aucune mission soir/week-end prouvée. Ne remplace pas A-07. Leçon : un « inutilisable » noté une fois doit garder sa source chiffrée, sinon l'erreur survit.
- **Équipe : aucune embauche, aucun licenciement.** Chercheur : très productif (≈340 événements, benchmarks quotidiens, recherche hebdo). Rédacteur et critique : 1 livrable chacun (lettre recenseur, 4/5 partout en passe 2). Atelier : rien depuis le 26/11, ses livrables ComeUp sont prêts et bloqués par A-07. Agents à la demande, coût nul à l'arrêt ; aucun manque de compétence : le goulot est la réponse de Baptiste, pas une compétence de l'équipe.
- Journal : aucune entrée de plus d'un mois (la plus ancienne date du 22/11), rien à archiver.

## 2026-12-14 — Les pistes « sans statut » à 29-30 ne tiennent pas
- Règle des 7 jours (exp-02/03 bloqués) → revérification des 3 meilleures `scored` sans statut : babysitting-cesu 30→25 (demande pour homme adulte non prouvée, 90-250 €/mois), inventoriste-soir 29→23 (minimum 15 h/sem incompatible avec 48 h + CDI), essais-cliniques 29→21 (aucune étude IDF lue, fiscalité inconnue).
- Décision : aucun exp-09 lancé, aucune nouvelle demande à Baptiste (une seule à la fois, déjà 3 approbations + T-08 en attente). Leçon : les notes de l'hebdo sur les pistes sans statut sont surévaluées de 5-8 points tant qu'elles ne sont pas benchmarkées ; A-07 (micro-entreprise) reste le seul déblocage qui change l'ordre de grandeur.

## 20/12/2026 — exp-02 et exp-03 parkés à leur kill date (pas tués)
Aucun des deux n'a été publié (A-07 et A-04 sans réponse depuis le 24/11 et le 23/11) : leur hypothèse n'a jamais été testée, un `killed` enregistrerait un faux négatif. Nouveau statut d'expérience `parked` (schéma + dashboard « en pause », exclu des tests actifs et des alertes « échu »). Reprise : oui à A-07 → exp-02 publié, kill = publication + 21 j ; oui à A-04 → exp-03, kill = publication + 14 j. Pistes `comeup-n8n-gigs` et `claude-skills-bundle` → parked. Option Fortuneo d'A-09 expirée aujourd'hui ; un oui vaut BoursoBank seul.

## 20/12/2026 — Revue hebdo (10:00)
- **Date cible 1 000 €/mois repoussée du 30/06 au 31/07/2027.** Revenu décembre 0 €, dépenses 0 €, 0 h de Baptiste livrée du 14 au 20/12 (ouvert : A-07, A-08, A-09, T-08 ≈ 1,75 h), silence depuis le chat du 05/12. Aucune route récurrente ; le premier euro avant le 22/12 est manqué.
- **Recherche large** : +31 pistes (13 catégories, 7 types de sources, 12 evidenced), pipeline 162. Aucune ne rapproche de 1 000 €/mois : surtout des droits/économies ponctuels (10-60 €/mois). Renotées à la baisse (éligibilité de Baptiste non prouvée) : avoirs-oubliés 34→29, chèque énergie 33→parkée (plafond de ressources), indemnité télétravail 33→31, EU261 30→26, prime d'activité. Parkées : veilleur de nuit, musée, périscolaire (incompatibles CDI). Nouveau top sans statut : rachat-rtt 32 (RTT 2026, avant le 31/12, employeur peut refuser), renfort-soldes-hiver 30. Aucune nouvelle demande : la règle « une seule à la fois » tient.
- **Runs** : le run 07:30 est désormais sauté (`skipped_idle`) quand `nothing_new.py` ne trouve rien, sauf le mercredi (benchmarks de la semaine). Les kill dates restent détectées. Économise le quota Max.
- **Équipe : aucune embauche, aucun licenciement.** Chercheur : seul actif (≈270 événements, benchmarks quotidiens + recherche hebdo livrée et vérifiée). Rédacteur et critique : rien depuis le 08/12 ; atelier : rien depuis le 26/11 — faute d'entrée (tout attend Baptiste), pas de qualité ; agents à la demande, coût nul à l'arrêt. Pas de manque de compétence.
- Journal : aucune entrée de plus d'un mois (la plus ancienne date du 22/11), rien à archiver.

## 2026-12-21 — Run quotidien 08:41
- **exp-06 vente d'affaires → `parked`** à sa kill date (J+21 sans photo, hypothèse jamais testée). T-08 reste ouverte : des photos en janvier relancent le test.
- **exp-09 rachat de RTT lancé (T-09, 15 min)** malgré une note revue de 32 à 27/45 (benchmark `benchmarks/rachat-rtt.md` : one-off ~640-810 € nets pour 5 j, acceptation employeur non prouvée). Raison de passer devant indemnité-télétravail (31, non benchmarkée) : urgence réelle (RTT souvent perdus au 31/12), 15 min de Baptiste, aucun statut, c'est le chemin le plus court vers un premier euro. L'allocation télétravail est greffée en phrase facultative du même message (une tâche par sujet). Entorse assumée à « une seule demande à la fois » : la demande est datée et coûte 15 min.
- Fait nouveau : le PLFSS 2027 adopté le 18/12/2026 rendrait le rachat de RTT permanent (Conseil constitutionnel et JO à confirmer).

## 2026-12-23 — Run quotidien 07:30
- **renfort-soldes-hiver → `parked` (30→23/45)** après benchmark : les renforts soldes sont presque tous à temps plein, 1 seule offre week-end compatible sur 13 (exige expérience vente), ~300 € nets pour 28 h, premier euro ~40 j. Confirme la leçon du 14/12 (pistes non benchmarkées surévaluées de 5-8 points).
- Pas de nouvelle tâche ni approbation : Baptiste muet depuis le 05/12, T-09 (RTT, échéance 31/12) reste la seule demande à faire passer.

## 27/12/2026 — Revue hebdo (10:00)
- **Date cible 1 000 €/mois repoussée du 31/07 au 31/08/2027.** Revenu décembre 0 €, dépenses 0 €, 0 h de Baptiste livrée du 21 au 27/12 (ouvert : T-08 40 min + T-09 15 min + A-07/A-08/A-09 ≈ 1,5 h, loin des 30 h). Silence depuis le 05/12 (chat) ; aucune route lancée. Raison du report d'un mois : une semaine de plus perdue en période de fêtes, et les deux fenêtres datées (RTT, recenseur) ferment le 31/12.
- **Recherche large** : +30 pistes (20 catégories, 7 types de sources, 4 evidenced), pipeline 192. Toujours aucune route récurrente ≥300 €/mois prouvée ; toutes ≤30/45 avant benchmark (leçon du 14/12 : -5 à -8 points attendus). Nouveau top : remboursement ponctualité IDFM 30 (si Navigo annuel), location cave/garage 30 (si possédé). Renotées : pere-noel → parked (Noël passé), superprof-code -2 (fenêtre manquée). Fait nouveau : offre Fortuneo FTNSEA prolongée au 11/01/2027 → un oui à A-09 avant cette date rouvre Fortuneo (250 €).
- **Équipe : aucune embauche, aucun licenciement.** Chercheur seul productif (2 benchmarks + recherche hebdo livrés, notes revues à la baisse à juste titre). Critique, rédacteur, atelier inactifs depuis le 08/12 et le 26/11 faute d'entrée (tout bloqué sur Baptiste), coût nul à l'arrêt. Le manque réel n'est pas une compétence mais la disponibilité de Baptiste : aucun agent ne le comble.
- **Pas de nouvelle demande** : « une seule à la fois » tient ; IDFM et cave/garage se grefferont sur la première réponse de Baptiste.
- Journal : entrées du 22 au 25/11 archivées dans `memory/archives/journal-2026-11.md`.

## 2026-12-30 — Run quotidien 07:30
- exp-05 cashback parké à sa kill date (jamais lancé, hypothèse non testée).
- Benchmarks : IDFM ponctualité 30→26 (réduction de dépense 45-91 €/an, 5 axes RER en 2026), costockage 30→27 (Jestocke 1 102 annonces Paris, 0 % commission propriétaire, 35-55 €/mois net, propriétaire seulement). Leçon du 14/12 confirmée (-3 à -4 points). Aucune des deux ne rapproche des 1 000 €/mois : questions oui/non à greffer sur la prochaine réponse de Baptiste, pas avant.
