"""Independent, handwritten v0.7 process relation. No E2/compiler imports.

The model argument is a compatibility check, never an executable rule source.
Semantic mutations must be compared with expectations from the original model.
Histories are separate: this oracle does not infer verification from maturity.
"""
from copy import deepcopy
from hashlib import sha256
import json

TRANSITION_IDS = tuple(f"T{i:02}" for i in range(15)) + tuple(f"P{i:02}" for i in range(6)) + tuple(f"W{i:02}" for i in range(1, 8))
MODEL_FINGERPRINT = "c13dad5d18c84edd5ef083433283a7de3632cd0ae38f478ae1a337191566d6d5"
EVIDENCE = {"simulation": True, "decision": "SIM_DEC", "reference": "SIM_REF", "quote": "SIM_QUOTE"}
APPROVAL = {"PLAN", "REQ", "AT"}
MATURE = {"approved", "baselined"}
TYPE_DEPS = {"PLAN": set(), "REQ": {"PLAN"}, "AT": {"REQ"}, "DES": {"REQ"}, "CODE": {"DES", "AT"}}
# Explicit role/from/to table is independent of production dispatch/expressions.
RULES = {
    "T00": (("A",), {"none"}, "draft"),
    "T01": (("A",), {"draft"}, "verified"),
    "T02": (("U",), {"verified"}, "approved"),
    "T03": (("U",), {"verified"}, "draft"),
    "T04": (("U",), {"approved", "verified"}, "baselined"),
    "T05": (("U",), {"verified", "approved", "baselined"}, "draft"),
    "T06": (("U",), {"verified", "baselined"}, "draft"),
    "T07": (("U",), {"draft", "verified", "approved", "baselined", "deferred"}, "superseded"),
    "T08": (("U",), {"draft", "verified", "approved", "baselined", "deferred"}, "withdrawn"),
    "T09": (("U",), {"draft", "verified"}, "deferred"),
    "T10": (("U",), {"deferred"}, "draft"),
    "T11": (("A",), {"draft", "verified", "approved", "baselined"}, "="),
    "T12": (("A",), {"verified", "approved", "baselined"}, "="),
    "T13": (("A",), {"draft"}, "draft"),
    "T14": (("A",), {"draft"}, "draft"),
    "P00": (("A", "R", "U"), {"none"}, "open"),
    "P01": (("A",), {"open"}, "asked"),
    "P02": (("U",), {"asked"}, "resolved"),
    "P03": (("U",), {"asked"}, "open"),
    "P04": (("U",), {"open", "asked"}, "deferred"),
    "P05": (("U", "A"), {"deferred"}, "open"),
    "W01": (("A",), {"in_preparation"}, "ready"),
    "W02": (("R",), {"ready"}, "reviewed"),
    "W03": (("R",), {"ready"}, "in_preparation"),
    "W04": (("U",), {"reviewed"}, "accepted"),
    "W05": (("U",), {"reviewed"}, "in_preparation"),
    "W06": (("A",), {"accepted"}, "in_preparation"),
    "W07": (("U",), {"in_preparation"}, "="),
}


def initial_world():
    """Literal standard Init, including IDs outside scope; no model execution."""
    return {
        "items": {
            "p1": {"id": "p1", "type": "PLAN", "state": "none", "depends_on": [], "predecessor": "none", "version": 0, "rejections": 0, "suspect": False},
            "r1": {"id": "r1", "type": "REQ", "state": "none", "depends_on": ["p1"], "predecessor": "none", "version": 0, "rejections": 0, "suspect": False},
            "r2": {"id": "r2", "type": "REQ", "state": "none", "depends_on": ["p1"], "predecessor": "none", "version": 0, "rejections": 0, "suspect": False},
            "d1": {"id": "d1", "type": "DES", "state": "none", "depends_on": ["r1"], "predecessor": "none", "version": 0, "rejections": 0, "suspect": False},
            "a1": {"id": "a1", "type": "AT", "state": "none", "depends_on": ["r1"], "predecessor": "none", "version": 0, "rejections": 0, "suspect": False},
            "a2": {"id": "a2", "type": "AT", "state": "none", "depends_on": ["r2"], "predecessor": "none", "version": 0, "rejections": 0, "suspect": False},
            "c1": {"id": "c1", "type": "CODE", "state": "none", "depends_on": ["a1", "d1"], "predecessor": "none", "version": 0, "rejections": 0, "suspect": False},
            "r3": {"id": "r3", "type": "REQ", "state": "none", "depends_on": ["p1"], "predecessor": "none", "version": 0, "rejections": 0, "suspect": False},
        },
        "questions": {},
        "releases": {1: {"number": 1, "state": "in_preparation", "scope": ["a1", "a2", "c1", "d1", "p1", "r1", "r2"], "snapshot": None, "acceptance": None}},
        "current_release": 1, "next_release_required": False,
    }


def dependents(world, ident):
    """Least fixed point over reverse edges, independent of E2 traversal."""
    reached = {ident}
    while True:
        enlarged = reached | {i for i, e in world["items"].items() if set(e["depends_on"]) & reached}
        if enlarged == reached:
            return reached - {ident}
        reached = enlarged


def _graph_ok(world, ident, ids):
    items = world["items"]
    if len(ids) != len(set(ids)) or any(i not in items for i in ids):
        return False
    if {items[i]["type"] for i in ids} != TYPE_DEPS[items[ident]["type"]]:
        return False
    # Kahn elimination checks the entire hypothetical graph, also outside scope.
    remaining = {i: set(ids if i == ident else e["depends_on"]) for i, e in items.items()}
    if any(not ds <= items.keys() for ds in remaining.values()):
        return False
    while remaining:
        roots = {i for i, ds in remaining.items() if not ds}
        if not roots:
            return False
        remaining = {i: ds - roots for i, ds in remaining.items() if i not in roots}
    return True


class _Stop(Exception):
    def __init__(self, outcome, code):
        self.outcome, self.code = outcome, code


def _require(ok, code, outcome="invalid"):
    if not ok:
        raise _Stop(outcome, code)


def _input_flag(inputs, name, item=None):
    """Missing external facts are invalid, never an implicit false fact."""
    _require(name in inputs, name)
    value = inputs[name]
    if item is not None:
        _require(isinstance(value, dict) and item in value, name)
        value = value[item]
    _require(type(value) is bool, name)
    return value


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _new_question(world, qid, attributes):
    _require(_text(qid) and qid not in world["questions"], "question_id")
    _require(isinstance(attributes, dict), "attributes")
    _require(not set(attributes) - {"kind", "blocking", "about", "requested_transition"}, "attributes")
    kind, blocking = attributes.get("kind", "general"), attributes.get("blocking")
    _require(kind in {"general", "change"} and type(blocking) is bool, "attributes")
    about, requested = attributes.get("about", "none"), attributes.get("requested_transition", "none")
    if kind == "general":
        _require("about" not in attributes and "requested_transition" not in attributes, "question_link")
        version = "none"
    else:
        _require(isinstance(about, str) and about in world["items"] and requested in {"T05", "T07"} and blocking, "question_link")
        _require(world["items"][about]["state"] != "none", "question_link")
        version = world["items"][about]["version"]
    return {"id": qid, "state": "open", "blocking": blocking,
            "age": max((q["age"] for q in world["questions"].values()), default=0) + 1,
            "kind": kind, "about": about, "about_version": version,
            "requested_transition": requested, "resolution": "none", "consumed": False}


def _validate(world, event, inputs):
    _require(isinstance(event, dict), "event")
    op = event.get("transition")
    _require(isinstance(op, str) and op in RULES, "transition")
    common = {"transition", "actor", "item", "question", "attributes", "evidence", "inputs"}
    extra = {"T00": {"predecessor"}, "T14": {"old_dependency", "new_dependency"}, "W03": {"findings"}}.get(op, set())
    _require(not set(event) - common - extra, "event_fields")
    _require(event.get("actor") in RULES[op][0], "actor", "refused")
    _require(not world["next_release_required"] or op == "W06", "pending_release", "refused")
    allowed = {"transition", "actor", "inputs", "evidence"}
    if op.startswith("T") or op == "W07":
        allowed.add("item")
        _require(isinstance(event.get("item"), str) and event["item"] in world["items"], "item")
    if op.startswith("P") or op in {"T05", "T07", "T12", "W05"}:
        allowed.add("question")
        _require(_text(event.get("question")), "question")
        if op in {"P01", "P02", "P03", "P04", "P05", "T05", "T07"}:
            _require(event["question"] in world["questions"], "question")
    if op == "T00":
        allowed.add("predecessor")
        p = event.get("predecessor", "none")
        _require(isinstance(p, str) and (p == "none" or p in world["items"]), "predecessor")
    if op == "T14":
        allowed |= {"old_dependency", "new_dependency"}
        for field in ("old_dependency", "new_dependency"):
            _require(isinstance(event.get(field), str) and event[field] in world["items"], field)
    if op == "P00":
        allowed.add("attributes")
    if op == "W03":
        allowed.add("findings")
        _require(isinstance(event.get("findings"), list), "findings")
    _require(not set(event) - allowed, "event_fields")
    _require(isinstance(inputs, dict) and isinstance(event.get("inputs", {}), dict), "inputs")
    combined = dict(inputs)
    # Both maps are explicit inputs of this call; no value is stored in world.
    combined.update(event.get("inputs", {}))
    for supplied in (inputs, event.get("inputs", {})):
        _require(not set(supplied) - {"checks_ok", "tests_ok", "unambiguous_answer", "resolution"}, "inputs")
        for flag in ("tests_ok", "unambiguous_answer"):
            if flag in supplied:
                _require(type(supplied[flag]) is bool, flag)
        if "checks_ok" in supplied:
            checks = supplied["checks_ok"]
            _require(isinstance(checks, dict) and all(i in world["items"] and type(v) is bool for i, v in checks.items()), "checks_ok")
    if op == "P02":
        q = world["questions"][event["question"]]
        resolution = combined.get("resolution")
        _require(resolution in ({"approved", "rejected"} if q["kind"] == "change" else {None, "answered"}), "resolution")
    elif "resolution" in event.get("inputs", {}):
        _require(event["inputs"]["resolution"] in {"approved", "rejected", "answered"}, "resolution")
    # Validate all created records before changing any output, including second finding.
    staged = deepcopy(world)
    if op == "P00":
        if event["question"] in staged["questions"]:
            _require("attributes" not in event, "attributes")
        else:
            q = _new_question(staged, event["question"], event.get("attributes", {}))
            staged["questions"][q["id"]] = q
    elif op == "T12":
        _new_question(staged, event["question"], {"kind": "change", "about": event["item"], "requested_transition": "T05", "blocking": True})
    elif op in {"W03", "W05"}:
        for qid in event["findings"] if op == "W03" else [event["question"]]:
            q = _new_question(staged, qid, {"blocking": True})
            staged["questions"][qid] = q
    return combined


def expected_step(model, before, event, inputs=None, *, bounds=None):
    """Return outcome/after/records/code; boundaries contain the legal successor.

    accepted/refused/invalid/unsupported/boundary distinguish process rules from
    input mistakes, unsupported model versions and finite exploration limits.
    bounds=None means unbounded relation; pass test_instance.bounds explicitly.
    """
    try:
        semantic = {k: v for k, v in model.items() if k != "test_instance"}
        fingerprint = sha256(json.dumps(semantic, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        _require(fingerprint == MODEL_FINGERPRINT, "model_semantics", "unsupported")
        data = _validate(before, event, {} if inputs is None else inputs)
        op = event["transition"]
        _require(not before["next_release_required"] or op == "W06", "pending_release", "refused")
        actors, source, target = RULES[op]
        _require(event["actor"] in actors, "actor", "refused")
        items, questions = before["items"], before["questions"]
        release = before["releases"][before["current_release"]]
        ident, qid = event.get("item"), event.get("question")
        e = items.get(ident)
        q = questions.get(qid)
        current_state = e["state"] if op.startswith("T") else (q["state"] if q else "none") if op.startswith("P") else release["state"]
        _require(current_state in source, "from", "refused")
        deps = [items[i] for i in e["depends_on"]] if e else []
        blockers = any(p["blocking"] and p["state"] in {"open", "asked"} for p in questions.values())
        guard = True
        if op == "T00":
            p = event.get("predecessor", "none")
            guard = _graph_ok(before, ident, e["depends_on"]) and (p == "none" or (p != ident and items[p]["type"] == e["type"] and items[p]["state"] == "superseded"))
        elif op == "T01":
            guard = not e["suspect"] and _input_flag(data, "checks_ok", ident) and all(d["state"] in MATURE for d in deps)
        elif op == "T02":
            guard = e["type"] in APPROVAL and not e["suspect"]
        elif op == "T03":
            guard = e["rejections"] < 2
        elif op == "T04":
            guard = not e["suspect"] and (e["state"] == "approved" or e["type"] not in APPROVAL) and all(d["state"] == "baselined" for d in deps)
        elif op in {"T05", "T07"}:
            guard = q["state"] == "resolved" and q["kind"] == "change" and q["resolution"] == "approved" and q["about"] == ident and q["about_version"] == e["version"] and q["requested_transition"] == op and not q["consumed"]
        elif op == "T06":
            guard = e["type"] not in APPROVAL
        elif op == "T11":
            guard = e["suspect"] and all(d["state"] in MATURE and not d["suspect"] for d in deps)
        elif op in {"T12", "T13"}:
            guard = e["suspect"]
        elif op == "T14":
            old, new = event["old_dependency"], event["new_dependency"]
            proposed = sorted((set(e["depends_on"]) - {old}) | {new})
            guard = (release["state"] == "in_preparation" and old in e["depends_on"] and items[old]["state"] == "superseded"
                     and items[new]["predecessor"] == old and items[new]["state"] == "baselined" and not items[new]["suspect"]
                     and old != new and new not in e["depends_on"] and new != ident and _graph_ok(before, ident, proposed)
                     and (ident not in release["scope"] or new in release["scope"]))
        elif op == "P01":
            opened = [p for p in questions.values() if p["state"] == "open"]
            guard = not any(p["state"] == "asked" for p in questions.values()) and all((not q["blocking"], q["age"]) <= (not p["blocking"], p["age"]) for p in opened)
        elif op == "P02":
            guard = _input_flag(data, "unambiguous_answer")
        elif op == "P04":
            guard = not q["blocking"]
        elif op == "W01":
            guard = (all(items[i]["state"] in {"baselined", "deferred", "superseded", "withdrawn"} and (items[i]["state"] != "baselined" or not items[i]["suspect"]) for i in release["scope"])
                     and _input_flag(data, "tests_ok") and not blockers)
        elif op == "W04":
            guard = not blockers
        elif op == "W06":
            guard = before["next_release_required"]
        elif op == "W07":
            p = e["predecessor"]
            guard = (ident not in release["scope"] and e["state"] == "baselined" and not e["suspect"] and p != "none"
                     and items[p]["state"] == "superseded" and p in release["scope"] and all(i in release["scope"] for i in e["depends_on"]))
        _require(guard, "guard", "refused")
        evidence = event.get("evidence", {})
        fields = {"T02": ("decision", "quote"), "T04": ("reference", "quote"), "T11": ("decision", "reference"), "T14": ("decision", "reference"), "P02": ("decision", "quote"), "W04": ("quote",), "W07": ("decision", "quote")}.get(op)
        if fields or event.get("evidence") is not None:
            _require(isinstance(evidence, dict) and evidence.get("simulation") is True
                     and not set(evidence) - {"simulation", "decision", "reference", "quote"}
                     and all(_text(evidence.get(f)) for f in (fields or ())), "evidence", "refused")
        out, records = deepcopy(before), []
        r = out["releases"][out["current_release"]]
        if op.startswith("T"):
            changed = out["items"][ident]
            if target != "=":
                changed["state"] = target
            if op == "T00":
                changed.update(version=1, predecessor=event.get("predecessor", "none"))
            elif op == "T03":
                changed["rejections"] += 1
            elif op in {"T05", "T06"}:
                changed.update(version=e["version"] + 1, rejections=0)
                if op == "T05":
                    changed["suspect"] = False
            elif op in {"T11", "T13"}:
                changed["suspect"] = False
            elif op == "T12":
                out["questions"][qid] = _new_question(before, qid, {"kind": "change", "blocking": True, "about": ident, "requested_transition": "T05"})
            elif op == "T14":
                changed["depends_on"] = proposed
            if op in {"T05", "T07"}:
                out["questions"][qid]["consumed"] = True
            if op in {"T05", "T06", "T07", "T08", "T14"}:
                for affected in dependents(before, ident):
                    out["items"][affected]["suspect"] = True
            if op in {"T05", "T06", "T07", "T08", "T09", "T10", "T14"} and ident in r["scope"]:
                if r["state"] in {"ready", "reviewed"}:
                    r["state"] = "in_preparation"
                elif r["state"] == "accepted":
                    out["next_release_required"] = True
        elif op.startswith("P"):
            if op == "P00":
                out["questions"][qid] = _new_question(before, qid, event.get("attributes", {}))
            else:
                out["questions"][qid]["state"] = target
                if op == "P02":
                    resolution = data["resolution"] if q["kind"] == "change" else "answered"
                    out["questions"][qid]["resolution"] = resolution
                    records = [{"kind": "decision", "id": evidence["decision"], "question": qid, "quote": evidence["quote"], "simulation": True,
                                "resolution": resolution, "about": q["about"], "about_version": q["about_version"], "requested_transition": q["requested_transition"]}]
        elif op == "W06":
            n = before["current_release"] + 1
            out["releases"][n] = {"number": n, "state": "in_preparation", "scope": deepcopy(r["scope"]), "snapshot": None, "acceptance": None}
            out.update(current_release=n, next_release_required=False)
        else:
            if target != "=":
                r["state"] = target
            if op in {"W03", "W05"}:
                for new_id in event["findings"] if op == "W03" else [qid]:
                    out["questions"][new_id] = _new_question(out, new_id, {"blocking": True})
            elif op == "W04":
                r["snapshot"] = {i: {k: deepcopy(v) for k, v in items[i].items() if k != "id"} for i in r["scope"]}
                r["acceptance"] = {"number": r["number"], "quote": evidence["quote"]}
            elif op == "W07":
                r["scope"] = sorted(set(r["scope"]) | {ident})
        # Observers are part of the same atomic transition.
        r = out["releases"][out["current_release"]]
        if any(out["items"][i]["suspect"] and not items[i]["suspect"] for i in r["scope"]):
            if r["state"] == "accepted":
                out["next_release_required"] = True
            elif r["state"] in {"ready", "reviewed"}:
                r["state"] = "in_preparation"
        if bounds is not None:
            for key, value in (("max_questions", len(out["questions"])), ("max_version", max(i["version"] for i in out["items"].values())), ("max_releases", len(out["releases"]))):
                if key in bounds and value > bounds[key]:
                    return {"outcome": "boundary", "after": out, "records": records, "code": key}
        return {"outcome": "accepted", "after": out, "records": records, "code": None}
    except _Stop as stop:
        return {"outcome": stop.outcome, "after": deepcopy(before), "records": [], "code": stop.code}
    except (TypeError, ValueError):
        return {"outcome": "invalid", "after": deepcopy(before), "records": [], "code": "input_type"}


def expected_enabled(model, before, event, inputs=None):
    return expected_step(model, before, event, inputs)["outcome"] == "accepted"


def expected_result(model, before, event, inputs=None):
    result = expected_step(model, before, event, inputs)
    if result["outcome"] != "accepted":
        raise ValueError((result["outcome"], result["code"]))
    return {"world": result["after"], "records": result["records"]}


def golden_steps():
    """28 full one-step expectations, expanded from manual deltas, not relation.

    These are injected contexts, not claims that a prefix was executed.
    Historical monitors must start empty or receive separately explicit history.
    """
    mature = initial_world()
    for i in mature["releases"][1]["scope"]:
        mature["items"][i].update(state="baselined", version=1)
    result = []
    for op in TRANSITION_IDS:
        before = deepcopy(mature)
        event = {"transition": op, "actor": RULES[op][0][0], "evidence": deepcopy(EVIDENCE)}
        inputs = {"checks_ok": {i: True for i in before["items"]}, "tests_ok": True, "unambiguous_answer": True}
        q = {"id": "q1", "state": "open", "blocking": True, "age": 1, "kind": "general", "about": "none", "about_version": "none", "requested_transition": "none", "resolution": "none", "consumed": False}
        item_delta, q_delta, release_delta, records = {}, {}, {}, []
        if op.startswith("T"):
            ident = "d1" if op == "T06" else "r2"
            event["item"] = ident
            source = {"T00": "none", "T01": "draft", "T02": "verified", "T03": "verified", "T04": "approved", "T05": "baselined", "T06": "baselined", "T07": "baselined", "T08": "baselined", "T09": "verified", "T10": "deferred", "T11": "baselined", "T12": "baselined", "T13": "draft", "T14": "draft"}[op]
            before["items"][ident]["state"] = source
            if op == "T00":
                before["items"][ident]["version"] = 0
            if op in {"T06", "T11", "T12", "T13"}:
                before["items"][ident]["suspect"] = True
            if op in {"T05", "T07"}:
                q.update(state="resolved", kind="change", about=ident, about_version=1, requested_transition=op, resolution="approved")
                before["questions"]["q1"] = q
                event["question"] = "q1"
                q_delta = {"consumed": True}
            target = RULES[op][2]
            if target != "=":
                item_delta[ident] = {"state": target}
            if op == "T00":
                item_delta[ident]["version"] = 1
            elif op == "T03":
                item_delta[ident]["rejections"] = 1
            elif op in {"T05", "T06"}:
                item_delta[ident].update(version=2, rejections=0)
                if op == "T05":
                    item_delta[ident]["suspect"] = False
            if op in {"T05", "T07", "T08"}:
                item_delta["a2"] = {"suspect": True}
            elif op == "T06":
                item_delta["c1"] = {"suspect": True}
            elif op in {"T11", "T13"}:
                item_delta.setdefault(ident, {})["suspect"] = False
            elif op == "T12":
                event["question"] = "q1"
                q.update(kind="change", about=ident, about_version=1, requested_transition="T05")
            elif op == "T14":
                # r2 depends on p1: cannot replace PLAN in this catalog.
                # Use a1 and the reserved REQ successor instead.
                event.update(item="a1", old_dependency="r1", new_dependency="r3")
                before["items"]["r2"]["state"] = "baselined"
                before["items"]["a1"].update(state="draft", suspect=True)
                before["items"]["r1"]["state"] = "superseded"
                before["items"]["r3"].update(state="baselined", version=1, predecessor="r1")
                before["releases"][1]["scope"].append("r3")
                item_delta = {"a1": {"depends_on": ["r3"]}, "c1": {"suspect": True}}
        elif op.startswith("P"):
            event["question"] = "q1"
            q["state"] = {"P00": "open", "P01": "open", "P02": "asked", "P03": "asked", "P04": "open", "P05": "deferred"}[op]
            if op == "P04":
                q["blocking"] = False
            if op == "P00":
                event["attributes"] = {"blocking": True}
            else:
                before["questions"]["q1"] = q
            q_delta = {"state": RULES[op][2]}
            if op == "P02":
                q_delta["resolution"] = "answered"
                records = [{"kind": "decision", "id": "SIM_DEC", "question": "q1", "quote": "SIM_QUOTE", "simulation": True, "resolution": "answered", "about": "none", "about_version": "none", "requested_transition": "none"}]
        else:
            before["releases"][1]["state"] = {"W01": "in_preparation", "W02": "ready", "W03": "ready", "W04": "reviewed", "W05": "reviewed", "W06": "accepted", "W07": "in_preparation"}[op]
            if op == "W03":
                event["findings"] = ["q1", "q2"]
            elif op == "W05":
                event["question"] = "q1"
            elif op == "W06":
                before["next_release_required"] = True
                before["releases"][1]["snapshot"] = {i: {k: deepcopy(v) for k, v in before["items"][i].items() if k != "id"} for i in before["releases"][1]["scope"]}
                before["releases"][1]["acceptance"] = {"number": 1, "quote": "FIRST_ACCEPTANCE"}
            elif op == "W07":
                event["item"] = "r3"
                before["items"]["r1"]["state"] = "superseded"
                before["items"]["r3"].update(state="baselined", version=1, predecessor="r1")
            if op not in {"W06", "W07"}:
                release_delta["state"] = RULES[op][2]
        after = deepcopy(before)
        for ident, delta in item_delta.items():
            after["items"][ident].update(delta)
        if op in {"P00", "T12", "W03", "W05"}:
            after["questions"]["q1"] = deepcopy(q)
        if op == "W03":
            after["questions"]["q2"] = dict(q, id="q2", age=2)
        if q_delta:
            after["questions"]["q1"].update(q_delta)
        after["releases"][1].update(release_delta)
        if op == "W04":
            after["releases"][1].update(snapshot={i: {k: deepcopy(v) for k, v in before["items"][i].items() if k != "id"} for i in before["releases"][1]["scope"]}, acceptance={"number": 1, "quote": "SIM_QUOTE"})
        elif op == "W06":
            after["releases"][2] = {"number": 2, "state": "in_preparation", "scope": deepcopy(before["releases"][1]["scope"]), "snapshot": None, "acceptance": None}
            after.update(current_release=2, next_release_required=False)
        elif op == "W07":
            after["releases"][1]["scope"] = sorted(before["releases"][1]["scope"] + ["r3"])
        result.append({"id": op, "before": before, "event": event, "inputs": inputs, "after": after, "records": records})
    return result


def refusal_cases():
    """Isolated manual refusals: every role/from, meaningful guards/evidence.

    Each case includes unchanged full after and empty records. More than one
    defect in an event is outside this table; do not infer priority from it.
    """
    cases = []
    for base in golden_steps():
        op = base["id"]
        for reason in ("actor", "from"):
            c = deepcopy(base)
            c["id"] = f"{op}/{reason}"
            if reason == "actor":
                # P00 admits every declared role; its only role refusal is unknown.
                c["event"]["actor"] = next((a for a in "ARU" if a not in RULES[op][0]), "UNKNOWN")
            elif op.startswith("T"):
                c["before"]["items"][c["event"]["item"]]["state"] = "draft" if op == "T00" else "withdrawn"
            elif op.startswith("P"):
                if op == "P00":
                    c["event"].pop("attributes")
                    c["before"]["questions"]["q1"] = deepcopy(base["after"]["questions"]["q1"])
                else:
                    c["before"]["questions"]["q1"]["state"] = "resolved"
            else:
                c["before"]["releases"][1]["state"] = "in_preparation" if op == "W06" else "accepted"
            c.update(outcome="refused", code=reason, after=deepcopy(c["before"]), records=[])
            cases.append(c)
        if op != "W06":
            c = deepcopy(base)
            c["before"]["next_release_required"] = True
            c.update(id=f"{op}/pending", outcome="refused", code="pending_release", after=deepcopy(c["before"]), records=[])
            cases.append(c)
        requirements = {"T02": ("decision", "quote"), "T04": ("reference", "quote"), "T11": ("decision", "reference"), "T14": ("decision", "reference"), "P02": ("decision", "quote"), "W04": ("quote",), "W07": ("decision", "quote")}.get(op, ())
        for field in ("simulation",) + requirements if requirements else ():
            c = deepcopy(base)
            c["event"]["evidence"].pop(field)
            c.update(id=f"{op}/evidence/{field}", outcome="refused", code="evidence", after=deepcopy(c["before"]), records=[])
            cases.append(c)
    return cases


def guard_cases():
    """Each mutation isolates one declarative guard conjunct in a legal command."""
    specs = [
        ("T00", "predecessor", [(('event', 'predecessor'), 'r1')]),
        ("T01", "checks", [(('inputs', 'checks_ok', 'r2'), False)]),
        ("T01", "own_suspect", [(('before', 'items', 'r2', 'suspect'), True)]),
        ("T01", "maturity", [(('before', 'items', 'p1', 'state'), 'draft')]),
        ("T02", "own_suspect", [(('before', 'items', 'r2', 'suspect'), True)]),
        ("T03", "budget", [(('before', 'items', 'r2', 'rejections'), 2)]),
        ("T04", "approval", [(('before', 'items', 'r2', 'state'), 'verified')]),
        ("T04", "baseline_dependency", [(('before', 'items', 'p1', 'state'), 'approved')]),
        ("T04", "own_suspect", [(('before', 'items', 'r2', 'suspect'), True)]),
        ("T06", "approval_type", [(('event', 'item'), 'r2')]),
        ("T11", "own_suspect", [(('before', 'items', 'r2', 'suspect'), False)]),
        ("T11", "dependency_withdrawn", [(('before', 'items', 'p1', 'state'), 'withdrawn')]),
        ("T11", "dependency_suspect", [(('before', 'items', 'p1', 'suspect'), True)]),
        ("T12", "own_suspect", [(('before', 'items', 'r2', 'suspect'), False)]),
        ("T13", "own_suspect", [(('before', 'items', 'r2', 'suspect'), False)]),
        ("T14", "release", [(('before', 'releases', 1, 'state'), 'reviewed')]),
        ("T14", "old_state", [(('before', 'items', 'r1', 'state'), 'withdrawn')]),
        ("T14", "predecessor", [(('before', 'items', 'r3', 'predecessor'), 'r2')]),
        ("T14", "new_maturity", [(('before', 'items', 'r3', 'state'), 'approved')]),
        ("T14", "new_suspect", [(('before', 'items', 'r3', 'suspect'), True)]),
        ("T14", "scope", [(('before', 'releases', 1, 'scope'), ['a1','a2','c1','d1','p1','r1','r2'])]),
        ("P02", "ambiguity", [(('inputs', 'unambiguous_answer'), False)]),
        ("P04", "blocking", [(('before', 'questions', 'q1', 'blocking'), True)]),
        ("W01", "tests", [(('inputs', 'tests_ok'), False)]),
        ("W01", "complete", [(('before', 'items', 'r2', 'state'), 'draft')]),
        ("W01", "suspect", [(('before', 'items', 'r2', 'suspect'), True)]),
        ("W06", "pending", [(('before', 'next_release_required'), False)]),
        ("W07", "maturity", [(('before', 'items', 'r3', 'state'), 'approved')]),
        ("W07", "suspect", [(('before', 'items', 'r3', 'suspect'), True)]),
        ("W07", "predecessor", [(('before', 'items', 'r3', 'predecessor'), 'none')]),
        ("W07", "old_state", [(('before', 'items', 'r1', 'state'), 'baselined')]),
    ]
    for op in ('T05', 'T07'):
        for field, value in [('state','open'), ('kind','general'), ('resolution','rejected'), ('about','r1'), ('about_version',2), ('requested_transition','T07' if op=='T05' else 'T05'), ('consumed',True)]:
            specs.append((op, field, [(('before','questions','q1',field),value)]))
    bases = {c['id']: c for c in golden_steps()}
    result = []
    for op, label, changes in specs:
        c = deepcopy(bases[op])
        for path, value in changes:
            node = c
            for key in path[:-1]:
                node = node[key]
            node[path[-1]] = deepcopy(value)
        c.update(id=f'{op}/guard/{label}', outcome='refused', code='guard', after=deepcopy(c['before']), records=[])
        result.append(c)
    return result


def invalid_input_cases():
    """Manual adapter regressions added after the independent R review.

    Includes refused actor/evidence inputs: outcome, not the catalog's name,
    distinguishes process denials from InputError. None of these expectations
    is obtained by calling expected_step or an E2/compiler helper.
    """
    bases = {c['id']: c for c in golden_steps()}
    cases = []

    def case(op, label, edits=(), removes=(), outcome='invalid', code='inputs'):
        c = deepcopy(bases[op])
        for path, value in edits:
            node = c
            for key in path[:-1]:
                node = node[key]
            node[path[-1]] = deepcopy(value)
        for path in removes:
            node = c
            for key in path[:-1]:
                node = node[key]
            node.pop(path[-1])
        c.update(id=f'{op}/input/{label}', outcome=outcome, code=code,
                 after=deepcopy(c['before']), records=[])
        cases.append(c)

    # Missing required facts differ from explicit false (the guard_cases table).
    case('T01', 'missing_checks_map', removes=[('inputs', 'checks_ok')], code='checks_ok')
    case('T01', 'missing_item_check', removes=[('inputs', 'checks_ok', 'r2')], code='checks_ok')
    case('P02', 'missing_unambiguous', removes=[('inputs', 'unambiguous_answer')], code='unambiguous_answer')
    case('W01', 'missing_tests', removes=[('inputs', 'tests_ok')], code='tests_ok')
    for op, field in [('T01', 'checks_ok'), ('P02', 'unambiguous_answer'), ('W01', 'tests_ok')]:
        case(op, 'empty_inputs', edits=[(('inputs',), {})], code=field)
    for actor in ('', 'AR', 'ARU', None):
        case('P00', f'nonexact_actor_{actor!r}', edits=[(('event', 'actor'), actor)], outcome='refused', code='actor')
    case('P05', 'nonexact_actor_UA', edits=[(('event', 'actor'), 'UA')], outcome='refused', code='actor')
    case('T00', 'missing_transition', removes=[('event', 'transition')], code='transition')
    case('T00', 'unknown_transition', edits=[(('event', 'transition'), 'UNKNOWN')], code='transition')
    case('T00', 'unknown_event_field', edits=[(('event', 'unexpected'), True)], code='event_fields')
    case('T00', 'missing_item', removes=[('event', 'item')], code='item')
    case('T00', 'unknown_item', edits=[(('event', 'item'), 'UNKNOWN')], code='item')
    case('T00', 'unknown_predecessor', edits=[(('event', 'predecessor'), 'UNKNOWN')], code='predecessor')
    for arg in ('old_dependency', 'new_dependency'):
        case('T14', f'missing_{arg}', removes=[('event', arg)], code=arg)
        case('T14', f'unknown_{arg}', edits=[(('event', arg), 'UNKNOWN')], code=arg)
    case('P01', 'missing_question', removes=[('event', 'question')], code='question')
    case('P01', 'unknown_question', edits=[(('event', 'question'), 'UNKNOWN')], code='question')
    case('P00', 'missing_blocking', removes=[('event', 'attributes', 'blocking')], code='attributes')
    case('P00', 'integer_blocking', edits=[(('event', 'attributes', 'blocking'), 1)], code='attributes')
    case('P00', 'unknown_attribute', edits=[(('event', 'attributes', 'unknown'), True)], code='attributes')
    case('P00', 'general_product_link', edits=[(('event', 'attributes', 'about'), 'r1')], code='question_link')
    case('P00', 'change_without_link', edits=[(('event', 'attributes', 'kind'), 'change')], code='question_link')
    case('P02', 'general_approved', edits=[(('event', 'inputs'), {'resolution': 'approved'})], code='resolution')
    case('P02', 'change_missing_resolution', edits=[
        (('before', 'questions', 'q1', 'kind'), 'change'),
        (('before', 'questions', 'q1', 'about'), 'r2'),
        (('before', 'questions', 'q1', 'about_version'), 1),
        (('before', 'questions', 'q1', 'requested_transition'), 'T05')], code='resolution')
    case('W03', 'duplicate_findings', edits=[(('event', 'findings'), ['q1', 'q1'])], code='question_id')
    case('W03', 'bad_second_finding', edits=[(('event', 'findings'), ['q1', ''])], code='question_id')
    case('W03', 'findings_not_list', edits=[(('event', 'findings'), 'q1')], code='findings')
    case('W01', 'integer_tests', edits=[(('inputs', 'tests_ok'), 1)], code='tests_ok')
    case('P02', 'integer_unambiguous', edits=[(('inputs', 'unambiguous_answer'), 1)], code='unambiguous_answer')
    case('T01', 'integer_check', edits=[(('inputs', 'checks_ok', 'r2'), 1)], code='checks_ok')
    case('T00', 'inputs_not_map', edits=[(('inputs',), [])])
    case('T00', 'event_inputs_not_map', edits=[(('event', 'inputs'), [])])
    case('T00', 'unknown_input', edits=[(('inputs', 'unknown'), True)])
    case('T00', 'optional_bad_evidence', edits=[(('event', 'evidence', 'simulation'), False)], outcome='refused', code='evidence')
    case('W04', 'unknown_evidence_field', edits=[(('event', 'evidence', 'unknown'), True)], outcome='refused', code='evidence')
    return cases


def valid_input_cases():
    """Positive adapter regression added after R: question IDs have no sentinel."""
    before = initial_world()
    after = deepcopy(before)
    after['questions']['none'] = {
        'id': 'none', 'state': 'open', 'blocking': False, 'age': 1,
        'kind': 'general', 'about': 'none', 'about_version': 'none',
        'requested_transition': 'none', 'resolution': 'none', 'consumed': False,
    }
    return [{
        'id': 'P00/input/literal_none_question_id',
        'before': before,
        'event': {'transition': 'P00', 'actor': 'A', 'question': 'none',
                  'attributes': {'blocking': False}},
        'inputs': {}, 'outcome': 'accepted', 'code': None,
        'after': after, 'records': [],
    }]


def mutant_expectations():
    """23 manually specified mutant successors, prepared for the new R check.

    `case` is the full original input/control record; `after` and `records`
    describe the mutated result. No mutated model or rule interpreter is run.
    Availability/Successor names identify the expected ORIGINAL-oracle failure;
    comparison against this mutant expectation should accept the exact result.
    """
    specs = [
        ('T02_actor', 'T02', 'actor', 'A', 'T02/actor'),
        ('T03_budget', 'T03', 'guard', 'true', 'T03/guard/budget'),
        ('T04_approval', 'T04', 'guard', 'true', 'T04/guard/approval'),
        ('T05_consumed', 'T05', 'remove', 'q.consumed := true', 'T05'),
        ('T06_suspect', 'T06', 'append', 'suspect := false', 'T06'),
        ('T07_consent', 'T07', 'guard', 'true', 'T07/guard/requested_transition'),
        ('T07_propagation', 'T07', 'remove', 'forall d in dependents(e): d.suspect := true', 'T07'),
        ('T08_state', 'T08', 'to', 'draft', 'T08'),
        ('T11_effect', 'T11', 'effects', [], 'T11'),
        ('T11_guard', 'T11', 'guard', 'suspect', 'T11/guard/dependency_withdrawn'),
        ('T13_effect', 'T13', 'effects', [], 'T13'),
        ('T14_propagation', 'T14', 'remove', 'forall d in pre_dependents(e): d.suspect := true', 'T14'),
        ('T14_predecessor', 'T14', 'append', 'predecessor := old_dependency.id', 'T14'),
        ('T14_guard', 'T14', 'guard', 'true', 'T14/guard/scope'),
        ('P01_guard', 'P01', 'guard', 'false', 'P01'),
        ('P02_resolution', 'P02', 'replace_resolution', None, 'P02'),
        ('P03_age', 'P03', 'append', 'age := age + 1', 'P03'),
        ('P04_guard', 'P04', 'guard', 'true', 'P04/guard/blocking'),
        ('W01_tests', 'W01', 'guard', 'true', 'W01/guard/tests'),
        ('W04_snapshot', 'W04', 'replace_snapshot', None, 'W04'),
        ('W06_history', 'W06', 'prepend', 'release.state := in_preparation', 'W06'),
        ('W07_scope', 'W07', 'effects', ['release.scope := {e.id}'], 'W07'),
        ('T10_counter', 'T10', 'append', 'rejections := 0', 'T10'),
    ]
    golden = {c['id']: c for c in golden_steps()}
    controls = golden | {c['id']: c for c in refusal_cases() + guard_cases()}
    availability = {'T02_actor', 'T03_budget', 'T04_approval', 'T07_consent',
                    'T11_guard', 'T14_guard', 'P01_guard', 'P04_guard', 'W01_tests'}
    result = []
    for name, op, field, value, case_id in specs:
        case = deepcopy(controls[case_id])
        # Full golden successors are manual tables. Preserve guard-context fields
        # below explicitly where these differ from the positive golden context.
        after, records = deepcopy(golden[op]['after']), deepcopy(golden[op]['records'])
        if name == 'T03_budget':
            after['items']['r2']['rejections'] = 3
        elif name == 'T05_consumed':
            after['questions']['q1']['consumed'] = False
        elif name == 'T06_suspect':
            after['items']['d1']['suspect'] = False
        elif name == 'T07_consent':
            after['questions']['q1']['requested_transition'] = 'T05'
        elif name == 'T07_propagation':
            after['items']['a2']['suspect'] = False
        elif name == 'T08_state':
            after['items']['r2']['state'] = 'draft'
        elif name in {'T11_effect', 'T13_effect'}:
            after['items']['r2']['suspect'] = True
        elif name == 'T11_guard':
            after['items']['p1']['state'] = 'withdrawn'
        elif name == 'T14_propagation':
            after['items']['c1']['suspect'] = False
        elif name == 'T14_predecessor':
            after['items']['a1']['predecessor'] = 'r1'
        elif name == 'T14_guard':
            after['releases'][1]['scope'] = deepcopy(case['before']['releases'][1]['scope'])
        elif name == 'P01_guard':
            after, records = deepcopy(case['before']), []
        elif name == 'P02_resolution':
            after['questions']['q1']['resolution'] = 'approved'
            records[0]['resolution'] = 'approved'
        elif name == 'P03_age':
            after['questions']['q1']['age'] = 2
        elif name == 'P04_guard':
            after['questions']['q1']['blocking'] = True
        elif name == 'W04_snapshot':
            # snapshot({}) produces an empty map, distinct from absent snapshot.
            after['releases'][1]['snapshot'] = {}
        elif name == 'W06_history':
            after['releases'][1]['state'] = 'in_preparation'
        elif name == 'W07_scope':
            after['releases'][1]['scope'] = ['r3']
        elif name == 'T10_counter':
            case['before']['items']['r2']['rejections'] = 2
            case['after']['items']['r2']['rejections'] = 2
            after['items']['r2']['rejections'] = 0
        result.append({
            'id': name, 'case': case, 'transition': op, 'field': field,
            'value': deepcopy(value),
            'expected_outcome': 'refused' if name == 'P01_guard' else 'accepted',
            'after': after, 'records': records,
            'invariant': 'Availability' if name in availability else 'Successor',
        })
    return result
