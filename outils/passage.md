# Passage automatique 3A Wealth (soir)

Ce fichier est la consigne complète d'un passage. Depuis le 17/12/2026, il y a UN passage par jour de bourse, le soir (19h23, heure de Paris), lancé par une tâche programmée récurrente : rien n'est à reprogrammer à la main. Un contrôle de fraîcheur (21h47) prévient Dylan si rien n'a été publié depuis 30 heures de bourse.

Règles détaillées (sources, structure des fichiers, suivi de thèse, marché) : outils/regles_analyse.md.

1. Si c'est un jour férié de la Bourse de Paris, arrête-toi là.
2. Dans /home/claude/terminal-satellite (le recloner si absent) : git pull, puis git config user.name "3A Wealth" et git config user.email "app@3awealth.invalid".
3. Cours : les lancements programmés de « Cours du soir » partent souvent avec plusieurs heures de retard. Si data/prices.json (champ genere) n'est pas d'aujourd'hui après 17h45 (Paris), lancer le workflow : gh api -X POST repos/ndzessady-byte/terminal-satellite/actions/workflows/prix.yml/dispatches -f ref=main, attendre la fin (gh api 'repos/ndzessady-byte/terminal-satellite/actions/runs?per_page=3', toutes les 30 s, 10 min maximum), puis git pull. Ensuite python3 outils/maj_flux.py.
4. python3 outils/controle.py <YYYY-MM-DD>. Lis PRIORITÉS, MOUVEMENTS DU JOUR, PUBLICATIONS MANQUÉES, RÉVISIONS DUES.
5. VEILLE (léger, toutes les valeurs) : sous-agents avec outils/consigne_veille.txt (date du jour et période dans le message), 3 groupes d'une dizaine de valeurs (ls data/analyses/valeurs), plus 1 agent macro/géo qui passe en revue les 7 points chauds et le snapshot. Budgets serrés : sans nouvelle, une recherche rapide suffit. Fusion : python3 outils/merge.py <json> <date>. Un champ "resultats": true marque l'analyse à réviser.
6. RÉVISION (lourd, seulement si due) : pour les 4 premières valeurs de RÉVISIONS DUES (priorités d'abord), un sous-agent par valeur avec outils/consigne_revision.txt, puis python3 outils/revision.py <json> <date>. Les autres attendent le passage suivant : la fiche affiche « À réviser » d'ici là, ce qui est honnête.
7. Marché : geo.json et snapshot.json (asOf, majLe, macro, semaine, semaineTexte, attention, rien qui reste d'une semaine précédente). La première phrase de geo.lecture est le titre de l'écran Aujourd'hui.
8. Contrôle après fusion : relancer controle.py ; TROUS, PUBLICATIONS MANQUÉES et NORMES doivent être vides (NORMES : 4 scénarios, prochaine date de publication, cours à jour) (sinon couvrir soi-même ; si un trou persiste, publier quand même et le dire dans le message de commit).
9. python3 outils/export_app.py data/analyses, commit « Analyses du <date> soir » signé 3A Wealth sans mention de Claude ni Co-Authored-By, git push (si refus : git pull --rebase puis push), vérifier git log -1.
10. Alerte à Dylan via SendUserMessage seulement si : thèse cassée, OPA, mouvement de plus de 10 % sur la séance, entrée en zone d'intérêt, suivi qui passe à « ko », point chaud qui passe à « eleve ». Sinon aucun message.
11. Rattrapage : si le dernier commit « Analyses du » date de plus de 30 heures de bourse, couvrir toute la période manquée.

Une valeur sous OPA (analyse.opa) : veille sur le calendrier de l'offre seulement, pas de révision classique.

Limite d'utilisation : si un passage échoue sur une limite (429 ou « weekly limit »), prévenir Dylan via SendUserMessage dès que la session reprend, puis rattraper. Le screener mensuel (le 1er à 9h47) utilise UN seul sous-agent.

Fiche complète d'une nouvelle valeur : outils/consigne_fiche.txt.
