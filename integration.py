"""Post-merger integration governance and synergy tracking."""
from dataclasses import dataclass
from math import isfinite
from typing import Sequence

class IntegrationInputError(ValueError):
    pass

@dataclass(frozen=True)
class Workstream:
    workstream_id: str
    name: str
    executive_sponsor: str
    accountable_owner: str
    day_one_critical: bool
    status: str
    dependency_ids: tuple[str,...]

@dataclass(frozen=True)
class Synergy:
    synergy_id: str
    description: str
    baseline: float
    target_run_rate: float
    realised_to_date: float
    implementation_cost: float
    owner: str
    evidence_reference: str
    status: str

def validate_integration(workstreams: Sequence[Workstream]) -> dict:
    if not workstreams: raise IntegrationInputError("at least one workstream is required")
    ids=[w.workstream_id.strip() for w in workstreams]
    if any(not x for x in ids) or len(ids)!=len(set(ids)):
        raise IntegrationInputError("workstream identifiers must be present and unique")
    known=set(ids); rows=[]
    for w in workstreams:
        if w.status not in {"NOT_STARTED","IN_PROGRESS","AT_RISK","BLOCKED","COMPLETE"}:
            raise IntegrationInputError("invalid workstream status")
        if not w.name.strip() or not w.executive_sponsor.strip() or not w.accountable_owner.strip():
            raise IntegrationInputError("name, sponsor and accountable owner are required")
        if set(w.dependency_ids)-known or w.workstream_id in w.dependency_ids:
            raise IntegrationInputError("unknown or self-referential dependency")
        rows.append({"workstream_id":w.workstream_id,"name":w.name,"day_one_critical":w.day_one_critical,
                     "status":w.status,"dependencies":list(w.dependency_ids),
                     "owner":w.accountable_owner,"sponsor":w.executive_sponsor})
    graph={w.workstream_id:w.dependency_ids for w in workstreams}
    visiting=set()
    visited=set()
    def visit(node):
        if node in visiting:
            raise IntegrationInputError("dependency cycle detected")
        if node in visited:
            return
        visiting.add(node)
        for dependency in graph[node]:
            visit(dependency)
        visiting.remove(node)
        visited.add(node)
    for node in graph:
        visit(node)
    open_critical=[w.workstream_id for w in workstreams if w.day_one_critical and w.status!="COMPLETE"]
    blocked=[w.workstream_id for w in workstreams if w.status=="BLOCKED"]
    return {"workstreams":rows,"day_one_critical_open":open_critical,"blocked_workstreams":blocked,
            "readiness":"NOT_READY" if open_critical or blocked else "WORKSTREAMS_RECORDED_COMPLETE",
            "note":"Operational evidence, rehearsals, authority and sign-off remain necessary."}

def track_synergies(items: Sequence[Synergy]) -> dict:
    ids=[x.synergy_id.strip() for x in items]
    if any(not x for x in ids) or len(ids)!=len(set(ids)):
        raise IntegrationInputError("synergy identifiers must be present and unique")
    rows=[]
    for x in items:
        values=(x.baseline,x.target_run_rate,x.realised_to_date,x.implementation_cost)
        if any(not isfinite(value) or value<0 for value in values):
            raise IntegrationInputError("financial values must be finite and non-negative")
        if not x.description.strip() or not x.owner.strip() or not x.evidence_reference.strip():
            raise IntegrationInputError("owner and evidence reference are required")
        if x.status not in {"IDENTIFIED","VALIDATED","IN_DELIVERY","REALISING","SUSTAINED","AT_RISK"}:
            raise IntegrationInputError("invalid synergy status")
        rows.append({"synergy_id":x.synergy_id,"description":x.description,"baseline":x.baseline,
                     "target_run_rate":x.target_run_rate,"realised_to_date":x.realised_to_date,
                     "implementation_cost":x.implementation_cost,
                     "net_realised_to_date":x.realised_to_date-x.implementation_cost,
                     "owner":x.owner,"evidence_reference":x.evidence_reference,"status":x.status})
    return {"synergies":rows,"gross_target_run_rate":sum(x.target_run_rate for x in items),
            "gross_realised_to_date":sum(x.realised_to_date for x in items),
            "implementation_costs":sum(x.implementation_cost for x in items),
            "net_realised_to_date":sum(x.realised_to_date-x.implementation_cost for x in items),
            "note":"Finance must validate baselines, evidence and double-counting controls."}

if __name__ == "__main__":
    print(validate_integration([Workstream("WS-01","Identity and access","CIO","IAM lead",True,"IN_PROGRESS",())]))
