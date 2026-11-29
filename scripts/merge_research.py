"""Fusionne un fichier de recherche hebdo dans memory/pipeline.json, sans doublons, et recalcule tous les totaux.
Usage : python scripts/merge_research.py memory/drafts/recherche-hebdo-AAAA-MM-JJ.json
"""
import json
import sys

W = {"time_to_first_euro": 2, "evidence": 2, "monthly_revenue": 1, "startup_cost": 1,
     "baptiste_hours": 1, "automation": 1, "risk": 1}


def total(scores):
    return sum(W[k] * scores[k] for k in W)


def merge(pipeline, research):
    ids = {l["id"] for l in pipeline["leads"]}
    added, skipped = [], []
    for l in research.get("new_leads", []):
        (skipped if l["id"] in ids else added).append(l["id"])
        if l["id"] not in ids:
            pipeline["leads"].append(l)
            ids.add(l["id"])
    by_id = {l["id"]: l for l in pipeline["leads"]}
    for u in research.get("updates_existing", []):
        lead = by_id.get(u.get("id"))
        if not lead:
            continue
        urls = {s["url"] for s in lead["sources"]}
        lead["sources"] += [s for s in u.get("new_sources", []) if s["url"] not in urls]
        if u.get("suggested_scores"):
            lead["scores"].update(u["suggested_scores"])
    for l in pipeline["leads"]:
        l["total"] = total(l["scores"])
    pipeline["leads"].sort(key=lambda l: (-l["total"], l.get("startup_cost_eur", 0)))
    return added, skipped


if __name__ == "__main__":
    if len(sys.argv) == 1:
        p = {"leads": [{"id": "a", "scores": dict.fromkeys(W, 1), "sources": []}]}
        r = {"new_leads": [{"id": "a", "scores": dict.fromkeys(W, 5), "sources": []},
                           {"id": "b", "scores": dict.fromkeys(W, 5), "sources": []}]}
        assert merge(p, r) == (["b"], ["a"]) and p["leads"][0]["total"] == 45
        print("self-check OK")
        sys.exit()
    pf = "memory/pipeline.json"
    p = json.load(open(pf, encoding="utf-8"))
    r = json.load(open(sys.argv[1], encoding="utf-8"))
    added, skipped = merge(p, r)
    json.dump(p, open(pf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"ajoutees {len(added)}, doublons ignores {skipped}, total pistes {len(p['leads'])}")
