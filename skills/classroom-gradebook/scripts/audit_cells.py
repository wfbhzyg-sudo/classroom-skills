"""Offline audit of scores and untouched comments on an existing set of cells."""
import json
import re
import sys
from decimal import Decimal

def number(value):
    if value is None:
        return None
    if not isinstance(value, str) or not re.fullmatch(r"-?[0-9]+(?:\.[0-9]+)?", value):
        raise ValueError
    return Decimal(value)

def unique_fields(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError
    return obj

def load(path, plan=False):
    with open(path, encoding="utf-8") as src:
        rows = json.load(src, object_pairs_hook=unique_fields)
    if not isinstance(rows, list) or (not rows and not plan):
        raise ValueError
    fields = {"key", "old", "new"} if plan else {"key", "score", "note"}
    result = {}
    for i, r in enumerate(rows, 1):
        if not isinstance(r, dict) or set(r) != fields:
            raise ValueError
        key = r["key"]
        if not isinstance(key, list) or len(key) < 3 or not all(
            isinstance(s, str) and s and s == s.strip() for s in key):
            raise ValueError
        k = tuple(key)
        if k in result:
            raise ValueError
        if plan:
            result[k] = (i, number(r["old"]), number(r["new"]))
        else:
            if r["note"] is not None and not isinstance(r["note"], str):
                raise ValueError
            result[k] = (i, number(r["score"]), r["note"])
    return result

def audit(before, plan, after):
    issues = {}
    def flag(kind, row):
        issues.setdefault(kind, []).append(row)
    changed = 0
    for k, (i, old, new) in plan.items():
        if k not in before or before[k][1] != old:
            flag("stale_plan", i)
        if old == new:
            flag("redundant_plan", i)
    for k, (i, score, note) in before.items():
        if k not in after:
            flag("missing_before_row_in_after", i)
            continue
        j, actual, new_note = after[k]
        changed += actual != score
        if actual != (plan[k][2] if k in plan else score):
            flag("target_mismatch_after" if k in plan else "unplanned_after", j)
        if note != new_note:
            flag("note_changed_after", j)
    for k in after.keys() - before.keys():
        flag("unexpected_after", after[k][0])
    return dict(before=len(before), planned=len(plan), after=len(after),
                changed_existing=changed, issues={k: sorted(v) for k,v in issues.items()})

if __name__ == "__main__":
    try:
        a, p, b = sys.argv[1:]
        result = audit(load(a), load(p, True), load(b))
    except (ValueError, OSError, RecursionError):
        sys.exit(2)
    print(json.dumps(result, sort_keys=True))
    sys.exit(int(bool(result["issues"])))
