# Lab 19: M&A, Corporate Development and Investment Governance

Advanced bilingual laboratory for transaction strategy, multidisciplinary due diligence, valuation, deal structuring, investment governance and post-merger integration.

## Senior-level scope
- Acquisition thesis, strategic alternatives, target universe, screening and prioritisation.
- Evidence register, source provenance, confidence, freshness, contradictions and audit trail.
- Quality of earnings, working capital, debt-like items, cash-free/debt-free and valuation bridge.
- Discounted cash flow, WACC, terminal value, scenario and sensitivity analysis.
- Commercial, customer, supplier, operational, legal, tax, regulatory, integrity and sanctions diligence.
- Enterprise architecture, IT, cyber security, privacy, data, software supply chain and resilience diligence.
- People, organisation, culture, ESG and geopolitical exposure.
- Deal structure, conditions precedent, representations, warranties, indemnities and approval gates.
- Integration management office, Day 1 readiness, operating model, synergy ownership and benefits tracking.
- Investment committee papers, decision logs, risk acceptance and post-investment review.

## Repository map
- `ma_model.py`: target screening, DCF and valuation sensitivity.
- `diligence.py`: evidence register and non-compensable deal gates.
- `integration.py`: integration workstreams and synergy tracking.
- `test_*.py`: automated unit and boundary tests.
- `data/sample_target.json`: synthetic case only.
- `docs/`: bilingual methodology, data dictionary, governance and advanced specification.
- `.github/workflows/quality.yml`: automated test and content checks.

## Run
Python 3.11 or later. No runtime third-party dependencies.
```bash
python -m unittest discover -v
python diligence.py
python integration.py
python run_sample.py
```

## Decision discipline
Weighted screening supports prioritisation. It does not approve an acquisition. Sanctions, integrity, beneficial ownership, competition, foreign investment, licensing, safety and other legal constraints are mandatory gates. Missing evidence is not a positive finding. A failed gate blocks progression and a pending gate requires a documented hold.

The DCF is conditional on user-supplied assumptions. A valuation paper must independently address comparables, normalised earnings, financing, purchase price mechanics, tax, purchase accounting and buyer-specific synergies. No fairness opinion, audit assurance, legal clearance, investment recommendation or regulatory approval is produced.

All sample data is synthetic. Do not commit personal, privileged, confidential or live transaction information to this public repository.

## Pathways
Corporate development and strategy; CISO and CIO transaction diligence; enterprise risk and governance consulting; international management research; institutional investment appraisal; enterprise development.

## Worked case and language
See the [bilingual worked case study](docs/CASE_STUDY_EN_FR.md) and [README.fr.md](README.fr.md). Methodology, data dictionary, governance and specification contain substantive English and French material.

MIT License.