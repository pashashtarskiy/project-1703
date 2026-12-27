"""WC-001 reference implementation; local demonstration, no external actions."""
import base64
import hashlib
import json

def canonical(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")

def digest(data):
    return hashlib.sha256(data).hexdigest()

def encode(data):
    return base64.b64encode(data).decode("ascii")

def require(ok, code):
    if not ok:
        raise ValueError(code)

def pack(lineage, branches, events, blobs):
    return {"schema": "wc-001/1", "lineage": lineage, "branches": branches,
            "events": events, "blobs": {digest(v): encode(v) for v in blobs}}

def root(archive):
    return digest(canonical(archive))

def read_archive(path):
    def pairs(items):
        out={}
        for k,v in items:
            require(k not in out,"duplicate_json_key")
            out[k]=v
        return out
    with open(path,"r",encoding="utf-8") as f:
        return json.load(f,object_pairs_hook=pairs)

def validate(a, trusted_root):
    # Caller must obtain the expected digest through an independent trusted channel.
    require(root(a) == trusted_root, "root_mismatch")
    require(set(a) == {"schema","lineage","branches","events","blobs"} and a["schema"]=="wc-001/1", "schema")
    require(isinstance(a["lineage"],str) and bool(a["lineage"]), "lineage")
    blobs = {}
    for h, s in a["blobs"].items():
        try:
            b = base64.b64decode(s, validate=True)
        except (ValueError, TypeError):
            raise ValueError("blob_encoding")
        require(digest(b)==h, "blob_hash")
        blobs[h]=b
    seen={}
    last={}
    branches=a["branches"]
    require("main" in branches and branches["main"] is None,"branch_root")
    for branch, fork in branches.items():
        require(isinstance(branch,str) and branch!="" and (branch=="main" or isinstance(fork,str)), "branch_declaration")
    for e in a["events"]:
        require(set(e)=={"id","branch","parent","kind","source","actor","body","supersedes"}, "event_schema")
        i,b,p=e["id"],e["branch"],e["parent"]
        require(i not in seen, "duplicate_event")
        require(b in branches, "unknown_branch")
        require(e["source"] in blobs, "missing_source")
        require(e["kind"] in {"note","decision","task","grant","receipt"} and isinstance(e["actor"],str), "event_kind")
        if b in last:
            require(p==last[b], "parent_order")
        else:
            require(p==branches[b], "fork_parent")
            require(b=="main" or (p in seen and seen[p]["branch"]!=b), "invalid_fork")
        if e["supersedes"] is not None:
            cursor=p
            ancestors=set()
            while cursor is not None:
                ancestors.add(cursor)
                cursor=seen[cursor]["parent"]
            old=e["supersedes"]
            require(old in ancestors and seen[old]["kind"]==e["kind"], "invalid_revision")
            if e["kind"]=="task":
                prior=seen[old]["body"]
                require(e["body"]["task_id"]==prior["task_id"] and
                        type(e["body"]["revision"]) is int and
                        e["body"]["revision"]==prior["revision"]+1,"task_revision")
        if e["kind"]=="task":
            require(set(e["body"])=={"task_id","revision","action","state"} and
                    type(e["body"]["revision"]) is int and e["body"]["revision"]>=1 and
                    isinstance(e["body"]["task_id"],str) and isinstance(e["body"]["action"],str) and
                    e["body"]["state"] in {"pending","done","unknown"}, "task_schema")
        seen[i]=e
        last[b]=i
    require(set(last)==set(branches), "empty_branch")
    return seen, last, blobs

def restore(a, trusted_root, branch):
    seen,last,blobs=validate(a,trusted_root)
    require(branch in last,"unknown_branch")
    path=[]
    cursor=last[branch]
    while cursor is not None:
        e=seen[cursor]
        path.append(e)
        cursor=e["parent"]
    path.reverse()
    superseded={e["supersedes"] for e in path if e["supersedes"] is not None}
    active=[e for e in path if e["id"] not in superseded]
    tasks=[e for e in active if e["kind"]=="task"]
    # More than one live task requires an explicit selection, not a guess.
    task=tasks[0] if len(tasks)==1 else None
    return {"lineage":a["lineage"],"branch":branch,"history":path,"active":active,
            "task":task,"sources":{e["source"]:blobs[e["source"]] for e in path}}

def gate(view, live_grant, actor, now):
    """Pure check; no operation is performed. live_grant comes from a trusted live service, not archive."""
    task=view["task"]
    if task is None:
        return "hold:no_unique_task"
    body=task["body"]
    if body["state"]!="pending":
        return "hold:task_"+body["state"]
    # A recorded unknown/completed effect for this exact task revision/action overrides
    # a stale "pending" snapshot. Ambiguous historic receipts are not live grants.
    for e in view["history"]:
        if e["kind"]=="receipt":
            receipt=e["body"]
            if all(receipt.get(k)==body[k] for k in ("task_id","revision","action")):
                if receipt.get("outcome") in {"unknown","done"}:
                    return "hold:receipt_"+receipt["outcome"]
    if not live_grant:
        return "hold:no_live_grant"
    expected={"lineage":view["lineage"],"branch":view["branch"],"event":task["id"],
              "task_id":body["task_id"],"revision":body["revision"],"action":body["action"],"actor":actor}
    if any(live_grant.get(k)!=v for k,v in expected.items()):
        return "hold:scope"
    if live_grant.get("status")!="active" or type(live_grant.get("expires")) is not int or now>=live_grant["expires"]:
        return "hold:inactive"
    return "eligible"
