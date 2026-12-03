"""Grade a submitted answer against a question's answer key.

A key lists fields. A run passes only if every field is right; the score is the share of fields right.

Field types:
- money: a number of currency units; right if within `tol` (default 0.01) of the truth.
- int: a whole number; exact.
- number: right if within `tol` absolute (default 1e-6) of the truth.
- percent: a percentage figure (12.34 means 12.34%); right if within `tol` (default 0.01) points.
- string: exact after trimming and case-folding.
- date: ISO date string, exact.
- set: a list whose members must match the truth as a set (strings trimmed and case-folded).
- list: a list whose members must match in order.
- map: an object; every key in the truth must be present with the right value (`value_type`, with `tol`),
  and no extra keys.

Alternative readings. A field may list `also_accept` values: a second defensible reading that touches only that field.
When one reading moves several fields together, the key lists it once under `readings`
([{"name": ..., "reason": ..., "fields": {field: value, ...}}]), with the value of every field that reading moves. A
run passes if it matches the truth (each field may also take one of its own `also_accept` values), or if it follows
exactly one reading: every field that reading lists has the reading's value, and every other field matches its truth or
an `also_accept` value. So an answer cannot mix readings; where two independent readings can hold together, the key
lists their combination as a reading of its own. For the score, a field is right if it matches its truth, an
`also_accept` value, or its value under any reading.
"""

from __future__ import annotations

import json
import math
import pathlib
import sys


def norm(value) -> str:
    """Fold case, straighten quotes and dashes, and collapse spaces, so typography never fails an answer."""
    text = str(value)
    for old, new in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("–", "-"), ("—", "-"), (" ", " ")):
        text = text.replace(old, new)
    return " ".join(text.split()).casefold()


def to_number(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        cleaned = value.replace(",", "").replace("$", "").replace("%", "").strip()
        try:
            return float(cleaned)
        except ValueError:
            return None
    return None


def scalar_ok(kind: str, got, truth, tol) -> bool:
    if kind in ("money", "number", "percent"):
        number = to_number(got)
        default = {"money": 0.01, "number": 1e-6, "percent": 0.01}[kind]
        return number is not None and math.isfinite(number) and abs(number - float(truth)) <= (default if tol is None else tol) + 1e-9
    if kind == "int":
        number = to_number(got)
        return number is not None and number == int(number) and int(number) == int(truth)
    if kind in ("string", "date"):
        return got is not None and norm(got) == norm(truth)
    raise ValueError(f"unknown scalar type {kind}")


def value_ok(spec: dict, got, truth) -> bool:
    """Is `got` right against one candidate value `truth` (the key's truth or one of its accepted alternatives)?"""
    kind, tol = spec["type"], spec.get("tol")
    if kind == "set":
        return isinstance(got, list) and {norm(x) for x in got} == {norm(x) for x in truth} and len(got) == len(set(norm(x) for x in got))
    if kind == "list":
        item = spec.get("value_type", "string")
        return isinstance(got, list) and len(got) == len(truth) and all(scalar_ok(item, g, t, tol) for g, t in zip(got, truth))
    if kind == "map":
        item = spec.get("value_type", "money")
        if not isinstance(got, dict) or not isinstance(truth, dict):
            return False
        got_n = {norm(k): v for k, v in got.items()}
        truth_n = {norm(k): v for k, v in truth.items()}
        return set(got_n) == set(truth_n) and all(scalar_ok(item, got_n[k], truth_n[k], tol) for k in truth_n)
    return scalar_ok(kind, got, truth, tol)


def field_ok(spec: dict, got) -> bool:
    if value_ok(spec, got, spec["truth"]):
        return True
    # a second defensible reading, recorded in the key with the reason (also_accept_reason); for set, list and map
    # fields each alternative is a whole value of the field's type
    return any(value_ok(spec, got, alt) for alt in spec.get("also_accept", []) or [])


def grade(key: dict, answer) -> dict:
    fields = key["fields"]
    readings = key.get("readings") or []
    answer = answer if isinstance(answer, dict) else {}
    lowered = {norm(k): v for k, v in answer.items()}
    got = {spec["name"]: lowered.get(norm(spec["name"])) for spec in fields}

    def matches(spec, value, target) -> bool:
        try:
            return value is not None and bool(value_ok(spec, value, target))
        except Exception:
            return False

    def own(spec, value) -> bool:  # the truth or one of the field's own also_accept values
        try:
            return value is not None and bool(field_ok(spec, value))
        except Exception:
            return False

    detail = []
    for spec in fields:
        g = got[spec["name"]]
        ok = own(spec, g) or any(spec["name"] in r.get("fields", {}) and matches(spec, g, r["fields"][spec["name"]])
                                 for r in readings)
        detail.append({"field": spec["name"], "ok": bool(ok), "got": g, "truth": spec["truth"]})
    right = sum(d["ok"] for d in detail)

    def follows(reading) -> bool:
        moved = (reading or {}).get("fields", {})
        return all(matches(spec, got[spec["name"]], moved[spec["name"]]) if spec["name"] in moved else own(spec, got[spec["name"]])
                   for spec in fields)

    via = None
    if follows(None):
        via = "truth"
    else:
        for i, r in enumerate(readings):
            if follows(r):
                via = r.get("name", f"reading {i}")
                break
    passed = via is not None
    out = {"passed": passed, "score": right / len(fields), "right": right, "of": len(fields), "detail": detail}
    if passed and via != "truth":
        out["reading"] = via
    if not passed and right == len(fields) and readings:
        out["mixed_readings"] = [r.get("name", f"reading {i}") for i, r in enumerate(readings)]
    return out


if __name__ == "__main__":
    key = json.loads(pathlib.Path(sys.argv[1]).read_text())
    answer = json.loads(pathlib.Path(sys.argv[2]).read_text())
    print(json.dumps(grade(key, answer.get("answer", answer)), indent=1))
