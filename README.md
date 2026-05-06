# Annex DE Jerry_Simba - ABC Phones Credit Portfolio Analysis

## Setup
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install pandas openpyxl matplotlib python-pptx
```

## Run order
```bash
python scripts/data_profiling.py
python scripts/data_cleaning.py
python scripts/feature_engineering.py
python scripts/quality_checks.py
python scripts/analysis.py
```

## Assumptions
- Credit CSV files are point-in-time portfolio snapshots; reporting date is inferred from file name when absent.
- Raw source files are immutable. Clean outputs include source filename and load timestamp for lineage.
- Missing customer/account keys are quarantined rather than silently dropped.
- Risk bands are engineering definitions for analysis, not final credit-policy rules.

## Outputs
- `outputs/data_quality_report.md`
- `outputs/cleaned_summary.csv`
- `outputs/portfolio_metrics.csv`
- `pipeline_design/architecture.png`
- `slides/Annex_DE_Presentation.pdf`
