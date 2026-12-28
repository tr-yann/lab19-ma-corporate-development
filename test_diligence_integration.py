import unittest
from diligence import DealGate, DiligenceInputError, EvidenceItem, evaluate_deal_gates, validate_evidence
from integration import IntegrationInputError, Synergy, Workstream, track_synergies, validate_integration

class DiligenceTests(unittest.TestCase):
    def item(self, **kw):
        d=dict(evidence_id="E1",workstream="Finance",assertion="Revenue reconciles",source="Ledger",
               owner="Finance lead",observed_on="2026-01-01",confidence=.9,status="SUPPORTED",
               materiality="HIGH",finding="Reconciled")
        d.update(kw); return EvidenceItem(**d)
    def test_evidence_coverage(self):
        self.assertEqual(validate_evidence([self.item()],"2026-06-30")["supported_item_coverage_pct"],100)
    def test_future_evidence_rejected(self):
        with self.assertRaises(DiligenceInputError): validate_evidence([self.item(observed_on="2027-01-01")],"2026-06-30")
    def test_duplicate_evidence_rejected(self):
        with self.assertRaises(DiligenceInputError): validate_evidence([self.item(),self.item()],"2026-06-30")
    def test_failed_gate_blocks(self):
        self.assertEqual(evaluate_deal_gates([DealGate("G1","Sanctions","FAIL","Potential prohibition")])["outcome"],"BLOCKED")
    def test_pending_gate_holds(self):
        self.assertEqual(evaluate_deal_gates([DealGate("G1","Ownership","PENDING","Documents absent")])["outcome"],"HOLD_PENDING_REVIEW")

class IntegrationTests(unittest.TestCase):
    def test_day_one_open_means_not_ready(self):
        w=Workstream("W1","Identity","CIO","IAM lead",True,"IN_PROGRESS",())
        self.assertEqual(validate_integration([w])["readiness"],"NOT_READY")
    def test_unknown_dependency_rejected(self):
        w=Workstream("W1","Identity","CIO","IAM lead",True,"COMPLETE",("W9",))
        with self.assertRaises(IntegrationInputError): validate_integration([w])
    def test_net_synergy(self):
        s=Synergy("S1","Licence savings",0,100,40,10,"CFO","FIN-1","REALISING")
        self.assertEqual(track_synergies([s])["net_realised_to_date"],30)
    def test_dependency_cycle_rejected(self):
        a=Workstream("W1","Identity","CIO","IAM",True,"COMPLETE",("W2",))
        b=Workstream("W2","Network","CIO","Network lead",True,"COMPLETE",("W1",))
        with self.assertRaises(IntegrationInputError): validate_integration([a,b])
    def test_non_finite_synergy_rejected(self):
        s=Synergy("S1","Licence savings",0,100,float("nan"),10,"CFO","FIN-1","REALISING")
        with self.assertRaises(IntegrationInputError): track_synergies([s])
    def test_all_not_applicable_gates_do_not_pass(self):
        result=evaluate_deal_gates([DealGate("G1","No applicable approval","NOT_APPLICABLE","Scope not established")])
        self.assertEqual(result["outcome"],"HOLD_PENDING_REVIEW")

if __name__=="__main__": unittest.main()
