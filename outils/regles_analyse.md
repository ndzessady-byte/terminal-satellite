# Règles d'analyse 3A Wealth

Reprises de l'ancienne tâche « Mise à jour Terminal Satellite » (septembre 2026), pour que les règles vivent dans le dépôt et pas dans une tâche programmée.

## Sources (obligatoire)
- Priorité : (1) source primaire de la société (communiqué, rapport, présentation, site investisseurs, calendrier financier) ; (2) agences et presse (Reuters, AP, Bloomberg, FT, Les Echos, Investir, L'Agefi, Boursorama actualités, presse locale) ; pour la géopolitique et l'énergie aussi AIE, OPEP, banques centrales, gouvernements ; (3) agrégateurs (Zonebourse, MarketScreener, Boursorama, ABC Bourse, Investing, stockanalysis).
- Zonebourse et MarketScreener = UNE seule source (même groupe), seulement pour le consensus, toujours recoupé.
- Chaque chiffre clé (CA, résultat, BPA, marge, dette nette, dividende, objectifs, dates) confirmé par la source primaire OU deux sources indépendantes ; sinon ancienne valeur ou null, et une ligne dans analyse.aVerifier.
- analyse.sources : sources primaires d'abord, 3 liens Zonebourse/MarketScreener maximum.
- Un plus haut ou plus bas sur un an cité dans un texte doit correspondre au flux data/prices.json.

## Dates d'une fiche
- analyse.veilleLe : dernière veille (même sans nouvelle).
- analyse.actuLe : dernière nouvelle ajoutée.
- analyse.revueLe : dernière VRAIE révision (scénarios, zone, note, verdict). Ne jamais la mettre à jour pour une simple nouvelle.
- analyse.aReviser / aReviserPour / aReviserDepuis : posés par merge.py quand une publication arrive, levés par revision.py.
- analyse.opa : {initiateur, prix, devise, annonce, engagements, fin, conditions} quand la valeur est sous offre.

## Structure de data/analyses/valeurs/<TICKER>.json
ticker, nom, pays, secteur, cours, coursLe, devise, capi, per26, per27, statut ("intacte"|"surveiller"|"cassee"|"proposee"), these, risque, faits [{d:"dd/mm",t}] (4 max), pub (YYYY-MM-DD|null), pubLabel, src, notes, yahoo, histo [["dd/mm", clôture]] (260 max), perf {m1,m3,m12},
analyse = {verdict, conviction ("faible"|"moyenne"|"forte"), revisions, fonda {score (/10), justif, qualite, croissance, bilan, valo, peg, piotroski, greenblatt}, tech {cours, coursLe, mm50, mm200, rsi14, haut52, bas52, support, resistance, tendance, stade (1-4), lecture, source}, actu [{d, fait, impact, horizon, lecture}] (4 max), scenarios [2 mois et 12 mois en devise ; 5 ans et 10-15 ans en %/an, chacun {horizon, unite, bas, central, haut, hypotheses}], zones {interet (« X à Y € : justification »), invalidation, sortie [...], catalyseurs [...]}, cadres, sources, aVerifier, plus les dates ci-dessus},
societe = {resume, fondee, siege, effectifs, site, histoire [{annee, fait}], modele, segments [{nom, part, detail}], geo [{zone, part}], clients, concurrents, avantage, dirigeants [{nom, role, depuis}], actionnariat, devise, devDividende, chiffres [{annee ("2025", "2026e"), ca, rn, margeOp, detteNette, dividende}], croire [...], questions [...], suivi, sources, aVerifier, verifieLe, corrections}.
Définitions : ca en millions ; rn = résultat net part du groupe ; margeOp en % (EBIT ou ROC publié) ; detteNette en millions (négatif = trésorerie nette) ; dividende par action au titre de l'exercice.
Fiche : exercices clos uniquement depuis la société ; après une publication annuelle, la ligne « e » devient réelle et on ajoute la suivante ; changement de dirigeant, d'actionnaire, acquisition : mise à jour + histoire ; toute erreur corrigée avec sa source dans corrections.

## Suivi de la thèse (societe.suivi)
{le, bilan (1 phrase), croire [{c, etat, reponse, preuve, source, prochain}], questions [{q, etat, reponse, preuve, source, prochain}]} ; etat : "ok", "watch", "ko", "nc". Un élément qui passe à "ko" : le mentionner dans analyse.actu et réexaminer le statut. Sans info récente : "nc", jamais inventé.

## Marché
- marche/matieres.json (soir, flux frais) : {genere, source, note, series}.
- marche/geo.json : {majLe, lecture (3 phrases, la première sert de titre à l'écran Aujourd'hui), points [6 à 8 : id, titre, region, niveau, tendance, resume, faits (6 max), matieres, valeurs, surveiller, sources], matieres, notes}.
- marche/snapshot.json (chaque passage) : asOf, majLe (ISO Europe/Paris), etf, macro (CAC 40, OAT 10 ans, écart OAT/Bund, taux de dépôt BCE, Brent, EUR/USD, un indice small caps), semaine, semaineTexte (3 lignes max), attention (2 à 3 points), exclues.

## Toujours
- Ne jamais inventer un chiffre. Français simple, sans tirets cadratins. Analyses, pas des ordres : jamais « achète » ou « vends ».
- Ne supprimer ni ajouter aucune valeur soi-même : c'est Dylan qui choisit.
- Si un outil demande une approbation dans un passage automatique, abandonner cette action et continuer jusqu'à la publication.
