# Credit Risk & Loan Default Analytics Dashboard (Power BI)

An end-to-end FinTech & credit risk analytics project built with **Python**, **MySQL**, and **Power BI Desktop**, featuring a warm high-contrast cream/espresso theme (`#F6F1E9` canvas, `#3E2723` headers, `#FFFDF9` KPI cards) and an interactive **What-If Loss Shock** simulator.

## Dashboard Preview
![Dashboard Overview](dashboard_overview.png)

## Dataset & Pipeline
- **Source:** Kaggle Credit Risk Dataset (`credit_risk_dataset.csv` — **32,408** cleaned records, **18** columns, **21.87%** baseline default rate).
- **Data Cleaning & Feature Engineering (Python):** Handled missing values and engineered `income_bracket`, `risk_tier`, and `estimated_loss`.
- **Database Storage (MySQL):** Loaded cleaned records into `credit_risk_db.loans_cleaned`.
- **BI & DAX Modeling (Power BI):** Built core measures (`Total Loans`, `Defaulted Loans`, `Default Rate %`, `Total Portfolio Amount`, `Total Estimated Loss`) plus dynamic stress-testing via `Shocked loss`.

## Key KPIs & Visuals
-- **Executive KPI Strip:** Total Loans (`32,408`), Default Rate (`21.87%`), Portfolio Value (`$310.88M`), Estimated Loss (`$46.16M` — dataset/column-based baseline, not a flat `Default Rate × Portfolio` product).
- **Default Rate % by Loan Grade:** Highlights risk escalation across grades.
- **Total Portfolio & Estimated Loss by Risk Tier:** Compares exposure vs. expected loss.
- **Default Rate % by Income Bracket:** Donut breakdown across borrower income segments.
- **Interactive Controls:** Sidebar slicers (`Risk Tier`, `Loan Grade`) and `Loss shock %` What-If parameter.
- **Methodology & Assumptions Note:** Baseline estimated loss reflects the underlying loan/loss fields rather than a uniform LGD across the book; making the implied LGD/recovery assumption explicit alongside the KPIs is planned for the next iteration.


## DAX Stress-Test Formula
```DAX
Shocked loss = [total estimated loss] * (1 + ('Loss shock %'[Loss shock % Value] / 100))
