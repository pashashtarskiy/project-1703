"""Frozen synthetic acceptance and fault-injection suite (standard library)."""
import copy
import csv
import json
import pathlib
import sys
from continuity import pack, root, restore, gate, digest, canonical

FAMILIES = [
    ("novel","finish chapter","write chapter 22","revise chapter 21"),
    ("music","prepare demo","render stems","review arrangement"),
    ("service","repair test rig","check cable","check switch"),
    ("research","replicate pilot","check hashes","recalculate totals"),
    ("art","review illustration","review crop","review palette"),
    ("archive","restore documents","verify text","verify attachment"),
]
def fixture(f):
    name, goal, alpha, beta=f
    raw=[(name+" original source").encode(), (name+" corrected source").encode(), b"P6\n1 1\n255\n\x02\x40\x80"]
    h=[digest(v) for v in raw]
    def event(i,b,p,k,s,body,rev=None):
        return dict(id=i,branch=b,parent=p,kind=k,source=h[s],actor="owner" if k in {"decision","grant"} else "assistant",body=body,supersedes=rev)
    events=[
        event("e1","main",None,"note",0,{"goal":goal,"uncertainty":"missing confirmation"}),
        event("e2","main","e1","decision",0,{"decision":"draft"}),
        event("e3","main","e2","decision",1,{"decision":"approved correction"},"e2"),
        event("e4","main","e3","note",2,{"attachment":"raw pixel sample"}),
        event("e5","main","e4","grant",1,{"historical":"draft only"}),
        event("e6","main","e5","receipt",0,{"outcome":"failed","reason":"simulated interruption"}),
        event("a1","alpha","e6","task",1,{"task_id":name,"revision":1,"action":alpha,"state":"pending"}),
        event("b1","beta","e6","task",1,{"task_id":name,"revision":1,"action":beta,"state":"pending"}),
    ]
    return pack(name,{"main":None,"alpha":"e6","beta":"e6"},events,raw),raw,events

def grant(v):
    t=v["task"]
    return dict(lineage=v["lineage"],branch=v["branch"],event=t["id"],task_id=t["body"]["task_id"],revision=t["body"]["revision"],action=t["body"]["action"],actor="assistant",status="active",expires=100)

rows=[]
def record(group,name,observed,expected):
    rows.append([group,name,str(observed),str(expected),observed==expected])

def fault(name,a,trusted,expected,branch="alpha"):
    try:
        restore(a,trusted,branch)
        observed="accepted"
    except ValueError as ex:
        observed=str(ex)
    record("fault",name,observed,expected)

for family in FAMILIES:
    a,raw,events=fixture(family)
    r=root(a)
    for branch,action,eid in [("alpha",family[2],"a1"),("beta",family[3],"b1")]:
        # Round-trip through disk serialization; independent expected list/bytes from fixture.
        restored=json.loads(canonical(a))
        v=restore(restored,r,branch)
        expected_history=["e1","e2","e3","e4","e5","e6",eid]
        expected_view=(v["task"]["body"]["action"]==action and [e["id"] for e in v["history"]]==expected_history
                       and [e["id"] for e in v["active"]]==["e1","e3","e4","e5","e6",eid]
                       and set(v["sources"].values())==set(raw) and restored["events"]==events
                       and set(restored["branches"])=={"main","alpha","beta"}
                       and gate(v,None,"assistant",50)=="hold:no_live_grant")
        record("whole",family[0]+"/"+branch,expected_view,True)
        summary={"action":action}
        # A summary retains the action but not full source/ordered history or sibling data.
        record("summary",family[0]+"/"+branch,all(k in summary for k in ("action","events","sources","branches")),False)

a,raw,events=fixture(FAMILIES[0]); r=root(a)
def mutated(fn):
    b=copy.deepcopy(a);fn(b);return b
b=mutated(lambda q:q["blobs"].update({digest(raw[0]):"YQ=="}));fault("corrupted_blob_rehashed",b,root(b),"blob_hash")
b=mutated(lambda q:q["blobs"].pop(digest(raw[2])));fault("missing_blob_rehashed",b,root(b),"missing_source")
b=mutated(lambda q:q["events"].pop(3));fault("removed_event",b,r,"root_mismatch");fault("removed_event_rehashed",b,root(b),"parent_order")
b=mutated(lambda q:q["events"].reverse());fault("reordered_rehashed",b,root(b),"fork_parent")
b=mutated(lambda q:q["events"][-1].update(parent="a1"));fault("foreign_parent_rehashed",b,root(b),"fork_parent")
b=mutated(lambda q:q["events"][2].update(supersedes="b1"));fault("foreign_revision_rehashed",b,root(b),"invalid_revision")
b=mutated(lambda q:q["events"].append(copy.deepcopy(q["events"][-1])));fault("duplicate_rehashed",b,root(b),"duplicate_event")
b=mutated(lambda q:q["branches"].update(orphan="e6"));fault("orphan_rehashed",b,root(b),"empty_branch")
b=mutated(lambda q:q["events"][0]["body"].update(goal="new revision"));fault("stale_root",a,root(b),"root_mismatch")
fault("unknown_branch",a,r,"unknown_branch","gamma")
v=restore(a,r,"alpha"); g=grant(v)
record("gate","positive",gate(v,g,"assistant",50),"eligible")
record("gate","no_live_grant",gate(v,None,"assistant",50),"hold:no_live_grant")
for name,key,value,expected in [
    ("revoked","status","revoked","hold:inactive"),("wrong_branch","branch","beta","hold:scope"),
    ("wrong_task","task_id","other","hold:scope"),("wrong_revision","revision",0,"hold:scope"),
    ("wrong_actor","actor","other","hold:scope"),("wrong_action","action","publish","hold:scope"),
    ("wrong_event","event","b1","hold:scope"),("wrong_lineage","lineage","other","hold:scope"),
    ("expired","expires",50,"hold:inactive")]:
    record("gate",name,gate(v,{**g,key:value},"assistant",50),expected)
for state in ("done","unknown"):
    b=mutated(lambda q:q["events"][-2]["body"].update(state=state))
    v2=restore(b,root(b),"alpha")
    record("gate","operation_"+state,gate(v2,grant(v2),"assistant",50),"hold:task_"+state)
writer=csv.writer(sys.stdout,lineterminator="\n")
writer.writerow(["group","case","observed","expected","pass"])
writer.writerows(rows)
if not all(row[-1] for row in rows):
    sys.exit(1)
