"""
Healthcare Patient & Hospital Analytics – India
Reproducible analysis of official public maternal-health indicators.
Run: python3 india_healthcare_analysis.py
Dependencies: pandas, matplotlib, openpyxl
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "01_Data"
OUT = ROOT / "03_Results"
CHARTS = ROOT / "04_Charts"
OUT.mkdir(exist_ok=True)
CHARTS.mkdir(exist_ok=True)

mmr = pd.read_csv(DATA / "india_state_maternal_mortality_srs.csv")
deliveries = pd.read_csv(DATA / "india_hmis_institutional_deliveries.csv")

# Data validation
required_mmr = {"State_UT", "SRS_2019_21", "SRS_2020_22", "SRS_2021_23"}
required_del = {"Financial_Year", "Institutional_Deliveries"}
assert required_mmr.issubset(mmr.columns), "MMR dataset columns are incomplete"
assert required_del.issubset(deliveries.columns), "HMIS dataset columns are incomplete"
assert mmr["State_UT"].isna().sum() == 0
assert deliveries["Institutional_Deliveries"].ge(0).all()
assert mmr[["SRS_2019_21","SRS_2020_22","SRS_2021_23"]].notna().all().all()

mmr["Change_2019_21_to_2021_23"] = mmr["SRS_2021_23"] - mmr["SRS_2019_21"]
mmr["Change_Percent"] = (mmr["Change_2019_21_to_2021_23"] / mmr["SRS_2019_21"] * 100).round(2)
deliveries["YoY_Change"] = deliveries["Institutional_Deliveries"].diff()
deliveries["YoY_Change_Percent"] = deliveries["Institutional_Deliveries"].pct_change().mul(100).round(2)

mmr.to_csv(OUT / "state_mmr_analysis.csv", index=False)
deliveries.to_csv(OUT / "institutional_deliveries_analysis.csv", index=False)

national = mmr.loc[mmr.State_UT.eq("India")].iloc[0]
total_change = int(deliveries.iloc[-1].Institutional_Deliveries - deliveries.iloc[0].Institutional_Deliveries)
total_pct = round((deliveries.iloc[-1].Institutional_Deliveries / deliveries.iloc[0].Institutional_Deliveries - 1)*100, 2)
findings = pd.DataFrame([
    ["India MMR, SRS 2021-23", int(national.SRS_2021_23), "per 100,000 live births"],
    ["Institutional deliveries, FY 2022-23", int(deliveries.iloc[0].Institutional_Deliveries), "HMIS count"],
    ["Institutional deliveries, FY 2024-25", int(deliveries.iloc[-1].Institutional_Deliveries), "HMIS count"],
    ["Change in deliveries, FY 2022-23 to FY 2024-25", total_change, "count"],
    ["Percentage change in deliveries", total_pct, "percent"],
], columns=["Metric","Value","Unit"])
findings.to_csv(OUT / "key_findings.csv", index=False)

plt.figure(figsize=(9,5))
plt.plot(deliveries.Financial_Year, deliveries.Institutional_Deliveries/1e6, marker="o")
plt.title("India: HMIS Institutional Deliveries")
plt.xlabel("Financial year"); plt.ylabel("Deliveries (millions)"); plt.grid(alpha=.3)
plt.tight_layout(); plt.savefig(CHARTS/"india_hmis_institutional_deliveries_trend.png", dpi=180); plt.close()

states = mmr[~mmr.State_UT.isin(["India","Other States"])].nlargest(10,"SRS_2021_23").sort_values("SRS_2021_23")
plt.figure(figsize=(9,6)); plt.barh(states.State_UT, states.SRS_2021_23)
plt.title("Ten highest listed State/UT MMR values (SRS 2021–23)")
plt.xlabel("Deaths per 100,000 live births"); plt.tight_layout()
plt.savefig(CHARTS/"top10_state_mmr_srs_2021_23.png", dpi=180); plt.close()

print("Analysis completed successfully.")
print(findings.to_string(index=False))
