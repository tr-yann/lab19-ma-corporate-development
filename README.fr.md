# Laboratoire 19 : Fusions-acquisitions, développement corporate et gouvernance des investissements

Laboratoire bilingue de niveau avancé consacré à la stratégie transactionnelle, aux audits multidisciplinaires, à la valorisation, à la structuration des opérations, à la gouvernance des investissements et à l'intégration après acquisition.

## Périmètre de niveau senior
- Thèse d'acquisition, alternatives stratégiques, univers de cibles, sélection et hiérarchisation.
- Registre des preuves, provenance des sources, confiance, fraîcheur, contradictions et piste d'audit.
- Qualité des résultats, besoin en fonds de roulement, éléments assimilables à de la dette, dette nette et passage à la valeur des titres.
- Flux de trésorerie actualisés, CMPC, valeur terminale, scénarios et sensibilités.
- Audits commercial, clients, fournisseurs, opérationnel, juridique, fiscal, réglementaire, intégrité et sanctions.
- Audits architecture d'entreprise, SI, cybersécurité, vie privée, données, chaîne logicielle et résilience.
- Capital humain, organisation, culture, ESG et exposition géopolitique.
- Structuration, conditions suspensives, déclarations, garanties, indemnisations et contrôles d'approbation.
- Bureau de gestion de l'intégration, préparation du premier jour, modèle opérationnel, responsables de synergies et suivi des bénéfices.
- Dossiers de comité d'investissement, journaux de décision, acceptation des risques et revue après investissement.

## Organisation
- `ma_model.py` : sélection des cibles, DCF et sensibilités.
- `diligence.py` : registre de preuves et contrôles transactionnels bloquants.
- `integration.py` : chantiers d'intégration et suivi des synergies.
- `test_*.py` : tests unitaires et tests de limites.
- `data/sample_target.json` : cas synthétique uniquement.
- `docs/` : méthodologie, dictionnaire de données, gouvernance et spécification bilingues.
- `.github/workflows/quality.yml` : tests automatisés et contrôles de contenu.

## Exécution
Python 3.11 ou supérieur. Aucune dépendance tierce à l'exécution.
```bash
python -m unittest discover -v
python diligence.py
python integration.py
python run_sample.py
```

## Discipline de décision
Le score pondéré sert à hiérarchiser les travaux. Il n'approuve pas une acquisition. Les sanctions, l'intégrité, les bénéficiaires effectifs, la concurrence, les investissements étrangers, les licences, la sécurité et les autres contraintes légales constituent des contrôles obligatoires. Une preuve absente n'est pas un constat favorable. Un contrôle en échec bloque la progression et un contrôle en attente impose une suspension documentée.

Le DCF dépend des hypothèses saisies. Un dossier de valorisation doit examiner séparément les comparables, les résultats normalisés, le financement, les mécanismes de prix, la fiscalité, la comptabilité d'acquisition et les synergies propres à l'acquéreur. Le laboratoire ne fournit ni avis d'équité, ni assurance d'audit, ni validation juridique, ni recommandation d'investissement, ni approbation réglementaire.

Toutes les données d'exemple sont synthétiques. Ne publiez aucune donnée personnelle, protégée par le secret, confidentielle ou issue d'une opération réelle dans ce dépôt public.

## Parcours
Développement corporate et stratégie ; audits d'acquisition RSSI et DSI ; conseil en risques et gouvernance ; recherche en management international ; évaluation institutionnelle des investissements ; développement d'entreprise.

## Étude de cas et langues
Voir l'[étude de cas bilingue](docs/CASE_STUDY.en-fr.md) et le [README anglais](README.md). La méthodologie, le dictionnaire, la gouvernance et la spécification comportent un contenu substantiel en français et en anglais.

Licence MIT.