# Data dictionary | Dictionnaire de données

## English
| Field | Meaning | Validation |
| --- | --- | --- |
| weight | Relative criterion importance | Finite, non-negative; total 1 |
| score | Analyst screening rating | 0 to 5 |
| evidence_confidence | Confidence in supporting evidence | 0 to 1 |
| observed_on | Evidence observation date | ISO date, not after cut-off |
| status | Evidence review state | OPEN, SUPPORTED, CONTRADICTED, NOT_TESTED, NOT_APPLICABLE |
| materiality | Transaction significance | LOW, MEDIUM, HIGH, CRITICAL |
| WACC | Discount rate for unlevered cash flow | Above terminal growth and below 1 |
| terminal_growth | Perpetual growth assumption | Non-negative and below WACC |
| deal gate | Non-compensable transaction condition | PASS, FAIL, PENDING, NOT_APPLICABLE |
| target_run_rate | Annualised synergy target | Non-negative, consistent currency |
| implementation_cost | Cost to realise benefit | Non-negative, same currency |

## Français
| Champ | Signification | Validation |
| --- | --- | --- |
| weight | Importance relative du critère | Finie, positive ou nulle ; total égal à 1 |
| score | Note d'analyse de la cible | De 0 à 5 |
| evidence_confidence | Confiance dans les preuves | De 0 à 1 |
| observed_on | Date d'observation de la preuve | Date ISO, au plus égale à la date de référence |
| status | État de revue de la preuve | OPEN, SUPPORTED, CONTRADICTED, NOT_TESTED, NOT_APPLICABLE |
| materiality | Importance transactionnelle | LOW, MEDIUM, HIGH, CRITICAL |
| WACC | Taux d'actualisation des flux disponibles pour tous les financeurs | Supérieur à la croissance terminale et inférieur à 1 |
| terminal_growth | Hypothèse de croissance perpétuelle | Positive ou nulle et inférieure au WACC |
| deal gate | Condition transactionnelle non compensable | PASS, FAIL, PENDING, NOT_APPLICABLE |
| target_run_rate | Objectif annualisé de synergie | Positif ou nul, devise cohérente |
| implementation_cost | Coût de réalisation du bénéfice | Positif ou nul, même devise |
