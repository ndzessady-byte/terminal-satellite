"""Applique une révision d'analyse (après une publication) aux fichiers de valeurs.
Usage : python3 outils/revision.py <fichier.json> <YYYY-MM-DD>   (depuis la racine du dépôt)
Format d'entrée : voir outils/consigne_revision.txt.
Effet : met à jour chiffres, fonda, scenarios, zones, verdict, conviction, statut ;
date la révision (analyse.revueLe, societe.verifieLe) et lève analyse.aReviser.
"""
import json, sys

src, date = sys.argv[1], sys.argv[2]
data = json.load(open(src))
for t, r in data.items():
    if t.startswith("_") or not isinstance(r, dict):
        continue
    f = f"data/analyses/valeurs/{t}.json"
    try:
        v = json.load(open(f))
    except FileNotFoundError:
        print("absent", t); continue
    a = v.setdefault("analyse", {})
    s = v.setdefault("societe", {})
    if r.get("chiffres"):
        lignes = {str(x.get("annee")): x for x in s.get("chiffres", [])}
        for x in r["chiffres"]:
            lignes[str(x.get("annee"))] = {**lignes.get(str(x.get("annee")), {}), **x}
        # une année publiée remplace son estimation « e »
        for x in r["chiffres"]:
            an = str(x.get("annee"))
            if not an.endswith("e"):
                lignes.pop(an + "e", None)
        s["chiffres"] = sorted(lignes.values(), key=lambda x: str(x.get("annee")))
    if r.get("fonda"):
        a.setdefault("fonda", {}).update(r["fonda"])
    if len(r.get("scenarios") or []) >= 2:
        a["scenarios"] = r["scenarios"]
    if r.get("zones"):
        a.setdefault("zones", {}).update(r["zones"])
    for k in ("verdict", "conviction"):
        if r.get(k):
            a[k] = r[k]
    if r.get("statut") in ("intacte", "surveiller", "cassee") and r["statut"] != v.get("statut"):
        print(f"statut {t} : {v.get('statut')} -> {r['statut']} ({r.get('statutRaison', '')})")
        v["statut"] = r["statut"]
    if r.get("suiviBilan"):
        s.setdefault("suivi", {})["bilan"] = r["suiviBilan"]
    if r.get("aVerifier"):
        a["aVerifier"] = r["aVerifier"]
    if r.get("sources"):
        l = a.setdefault("sources", [])
        for u in reversed(r["sources"]):
            if u in l:
                l.remove(u)
            l.insert(0, u)
    a["revueLe"] = date
    s["verifieLe"] = date
    for k in ("aReviser", "aReviserPour", "aReviserDepuis"):
        a.pop(k, None)
    json.dump(v, open(f, "w"), ensure_ascii=False, indent=1)
    print("révisée", t)
