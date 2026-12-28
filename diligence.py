"""Evidence-aware due diligence register and mandatory transaction gates."""
from dataclasses import dataclass
from datetime import date
from typing import Sequence

class DiligenceInputError(ValueError):
    pass

@dataclass(frozen=True)
class EvidenceItem:
    evidence_id: str
    workstream: str
    assertion: str
    source: str
    owner: str
    observed_on: str
    confidence: float
    status: str
    materiality: str
    finding: str

@dataclass(frozen=True)
class DealGate:
    gate_id: str
    description: str
    status: str
    rationale: str

def validate_evidence(items: Sequence[EvidenceItem], as_of: str) -> dict:
    try:
        cutoff = date.fromisoformat(as_of)
    except ValueError as exc:
        raise DiligenceInputError("as_of must be an ISO date") from exc
    ids = [x.evidence_id.strip() for x in items]
    if any(not x for x in ids) or len(ids) != len(set(ids)):
        raise DiligenceInputError("evidence identifiers must be present and unique")
    rows, stale = [], []
    for x in items:
        if x.status not in {"OPEN","SUPPORTED","CONTRADICTED","NOT_TESTED","NOT_APPLICABLE"}:
            raise DiligenceInputError("invalid evidence status")
        if x.materiality not in {"LOW","MEDIUM","HIGH","CRITICAL"}:
            raise DiligenceInputError("invalid materiality")
        if not 0 <= x.confidence <= 1:
            raise DiligenceInputError("confidence must be between 0 and 1")
        if not all(v.strip() for v in (x.workstream,x.assertion,x.source,x.owner,x.finding)):
            raise DiligenceInputError("evidence fields must be complete")
        try:
            observed = date.fromisoformat(x.observed_on)
        except ValueError as exc:
            raise DiligenceInputError("observed_on must be an ISO date") from exc
        if observed > cutoff:
            raise DiligenceInputError("future-dated evidence is not permitted")
        age = (cutoff-observed).days
        if age > 365: stale.append(x.evidence_id)
        rows.append({"evidence_id":x.evidence_id,"workstream":x.workstream,"status":x.status,
                     "materiality":x.materiality,"confidence_pct":round(x.confidence*100,1),
                     "age_days":age,"stale":age>365,"owner":x.owner})
    supported = sum(x.status == "SUPPORTED" for x in items)
    return {"assessment_cutoff":as_of,"evidence_count":len(items),"supported_count":supported,
            "supported_item_coverage_pct":round(supported/len(items)*100,2) if items else 0,
            "stale_evidence_ids":stale,"register":rows,
            "limitations":["Item coverage is not transaction completeness.","Authenticity, independence and sufficiency require reviewer judgement."]}

def evaluate_deal_gates(gates: Sequence[DealGate]) -> dict:
    if not gates: raise DiligenceInputError("at least one mandatory gate is required")
    ids=[g.gate_id.strip() for g in gates]
    if any(not x for x in ids) or len(ids)!=len(set(ids)):
        raise DiligenceInputError("gate identifiers must be present and unique")
    for g in gates:
        if g.status not in {"PASS","FAIL","PENDING","NOT_APPLICABLE"}:
            raise DiligenceInputError("invalid gate status")
        if not g.description.strip() or not g.rationale.strip():
            raise DiligenceInputError("gate description and rationale are required")
    failed=[g.gate_id for g in gates if g.status=="FAIL"]
    pending=[g.gate_id for g in gates if g.status=="PENDING"]
    passed=[g.gate_id for g in gates if g.status=="PASS"]
    outcome="BLOCKED" if failed else "HOLD_PENDING_REVIEW" if pending or not passed else "GATES_RECORDED_AS_PASSED"
    return {"outcome":outcome,"failed_gate_ids":failed,"pending_gate_ids":pending,
            "gates":[g.__dict__ for g in gates],
            "note":"Recording passed gates is not legal, regulatory, board or investment approval."}

if __name__ == "__main__":
    sample=[EvidenceItem("EV-01","Finance","Revenue reconciliation","Audited statements","Finance lead",
                         "2026-01-15",0.95,"SUPPORTED","HIGH","Reconciled to sample ledger.")]
    print(validate_evidence(sample,"2026-06-30"))
    print(evaluate_deal_gates([DealGate("G-01","Ownership verified","PENDING","Documents outstanding.")]))
