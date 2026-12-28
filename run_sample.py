"""Run the synthetic Lab 19 transaction case and print an auditable summary."""
import json
from ma_model import DCFInputs, ScreeningCriterion, dcf_sensitivity, screen_target, value_target
from diligence import DealGate, EvidenceItem, evaluate_deal_gates, validate_evidence
from integration import Synergy, Workstream, track_synergies, validate_integration

screen = screen_target([
    ScreeningCriterion("strategic_fit", .30, 4.0, .85),
    ScreeningCriterion("market_position", .20, 3.5, .70),
    ScreeningCriterion("financial_quality", .20, 3.0, .80),
    ScreeningCriterion("operational_fit", .15, 4.0, .60),
    ScreeningCriterion("technology_and_cyber", .15, 3.0, .75),
])
inputs = DCFInputs(
    revenue=[120, 128, 136], ebitda_margin=[.16, .17, .18],
    da_pct_revenue=[.03, .03, .03], capex_pct_revenue=[.04, .04, .04],
    nwc_investment_pct_revenue=[.02, .02, .02],
    synergy_run_rate=[1, 2, 3], synergy_realisation=[.3, .6, .8],
    integration_costs=[2, 1, .5], tax_rate=.25, wacc=.10,
    terminal_growth=.02, gross_debt=18, cash=4,
    debt_like_items=2, working_capital_shortfall=1,
)
valuation = value_target(inputs)
sensitivity = dcf_sensitivity(inputs, [.09, .10, .11], [.01, .02])
evidence = validate_evidence([
    EvidenceItem("EV-FIN-01", "Finance", "Revenue reconciliation", "Synthetic audited ledger",
                 "Finance lead", "2026-03-01", .9, "SUPPORTED", "HIGH",
                 "Illustrative reconciliation completed."),
    EvidenceItem("EV-CYB-01", "Technology and cyber", "Privileged access review",
                 "Synthetic access review", "Security lead", "2026-05-01", .7,
                 "SUPPORTED", "HIGH", "Sample control evidence recorded."),
], "2026-06-30")
gates = evaluate_deal_gates([
    DealGate("G-OWN", "Beneficial ownership", "PASS", "Synthetic documents reviewed."),
    DealGate("G-SAN", "Sanctions and integrity", "PASS", "Illustrative specialist clearance recorded."),
    DealGate("G-REG", "Regulatory approval path", "PASS", "Illustrative requirements mapped."),
])
integration = validate_integration([
    Workstream("WS-01", "Identity and access", "CIO", "IAM lead", True, "COMPLETE", ()),
    Workstream("WS-02", "Finance systems", "CFO", "ERP lead", True, "COMPLETE", ("WS-01",)),
])
synergies = track_synergies([
    Synergy("SYN-01", "Consolidate duplicate licences", 0, 1.5, .8, .2,
            "CFO", "SYNTH-FIN-01", "REALISING"),
])
print(json.dumps({
    "case": "SAMPLE-MA-001",
    "notice": "Synthetic training case. Not a real target or transaction.",
    "screening": screen,
    "valuation": valuation,
    "sensitivity": sensitivity,
    "evidence_register": evidence,
    "mandatory_gates": gates,
    "integration_readiness": integration,
    "synergy_tracking": synergies,
}, indent=2))
