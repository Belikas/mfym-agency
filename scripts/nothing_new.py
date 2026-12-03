"""Code 0 si rien n'a bougé depuis le dernier run (le lanceur saute alors les runs Sonnet), 1 sinon.

Nouveau = ligne d'inbox non traitée, approbation répondue non traitée, kill date atteinte
sur un test non décidé, case de kickoff non cochée.
"""
import datetime
import glob
import json
import sys
from pathlib import Path

M = Path(__file__).resolve().parent.parent / "memory"


def reasons(today):
    for line in (M / "inbox.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip() and not json.loads(line).get("processed"):
            yield "inbox"
    for a in json.loads((M / "approvals.json").read_text(encoding="utf-8"))["approvals"]:
        if a["status"] in ("yes", "no") and not a.get("acted_on"):
            yield "approval " + a["id"]
    for f in glob.glob(str(M / "experiments" / "*.json")):
        e = json.loads(Path(f).read_text(encoding="utf-8"))
        if e.get("status") in ("running", "blocked", "ready") and e.get("kill_date", "9999") <= today:
            yield "kill " + Path(f).stem
    k = M / "kickoff.md"
    if k.exists() and "- [ ]" in k.read_text(encoding="utf-8"):
        yield "kickoff"


if __name__ == "__main__":
    found = list(reasons(datetime.date.today().isoformat()))
    print(", ".join(found) or "rien de nouveau")
    sys.exit(1 if found else 0)
