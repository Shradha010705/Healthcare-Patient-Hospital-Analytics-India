"""
Healthcare Analytics Application – India
Object-oriented, file-based analysis using the supplied official-source CSV files.
Concepts: abstraction (ABC), inheritance, encapsulation, polymorphism,
file handling, exception handling and data validation.
Run from the project root:
    python3 02_Source_Code/healthcare_analytics_app.py
"""
from abc import ABC, abstractmethod
from pathlib import Path
import csv
import json
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "01_Data"
OUTPUT_DIR = PROJECT_ROOT / "03_Results"
OUTPUT_DIR.mkdir(exist_ok=True)

class DataSource(ABC):
    """Abstract interface for loading project datasets."""
    @abstractmethod
    def load(self, filename: str) -> pd.DataFrame:
        pass

class CSVDataSource(DataSource):
    """Concrete CSV data reader with file and parsing error handling."""
    def load(self, filename: str) -> pd.DataFrame:
        path = DATA_DIR / filename
        try:
            if not path.exists():
                raise FileNotFoundError(f"Required data file not found: {path}")
            frame = pd.read_csv(path)
            if frame.empty:
                raise ValueError(f"The dataset is empty: {filename}")
            return frame
        except (FileNotFoundError, pd.errors.ParserError, UnicodeDecodeError) as exc:
            raise RuntimeError(f"Could not load {filename}: {exc}") from exc

class HealthcareDataset:
    """Encapsulates the two healthcare data tables and validates their schema."""
    def __init__(self, mmr_frame: pd.DataFrame, delivery_frame: pd.DataFrame):
        self.__mmr = mmr_frame.copy()
        self.__deliveries = delivery_frame.copy()
        self.__validate()

    def __validate(self):
        mmr_cols = {"State_UT", "SRS_2019_21", "SRS_2020_22", "SRS_2021_23"}
        delivery_cols = {"Financial_Year", "Institutional_Deliveries"}
        if not mmr_cols.issubset(self.__mmr.columns):
            raise ValueError("MMR dataset is missing required columns.")
        if not delivery_cols.issubset(self.__deliveries.columns):
            raise ValueError("Delivery dataset is missing required columns.")
        if self.__mmr[list(mmr_cols - {"State_UT"})].isna().any().any():
            raise ValueError("MMR dataset contains missing numeric values.")
        if (self.__deliveries["Institutional_Deliveries"] < 0).any():
            raise ValueError("Delivery counts cannot be negative.")

    @property
    def mmr(self):
        return self.__mmr.copy()

    @property
    def deliveries(self):
        return self.__deliveries.copy()

class AnalyticsEngine(ABC):
    @abstractmethod
    def analyse(self, dataset: HealthcareDataset) -> dict:
        pass

class MaternalHealthAnalytics(AnalyticsEngine):
    """Calculates summary indicators and rankings without changing source data."""
    def analyse(self, dataset: HealthcareDataset) -> dict:
        mmr = dataset.mmr
        deliveries = dataset.deliveries
        india = mmr.loc[mmr["State_UT"].eq("India")]
        if india.empty:
            raise ValueError("National India row is missing from the MMR table.")
        national_mmr = int(india.iloc[0]["SRS_2021_23"])
        start = int(deliveries.iloc[0]["Institutional_Deliveries"])
        end = int(deliveries.iloc[-1]["Institutional_Deliveries"])
        change = end - start
        pct = round((change / start) * 100, 2) if start else 0.0
        states = mmr[~mmr["State_UT"].isin(["India", "Other States"])].copy()
        states["Change"] = states["SRS_2021_23"] - states["SRS_2019_21"]
        highest = states.nlargest(5, "SRS_2021_23")[["State_UT", "SRS_2021_23"]]
        lowest = states.nsmallest(5, "SRS_2021_23")[["State_UT", "SRS_2021_23"]]
        return {
            "india_mmr_srs_2021_23": national_mmr,
            "deliveries_fy_2022_23": start,
            "deliveries_fy_2024_25": end,
            "delivery_change": change,
            "delivery_change_percent": pct,
            "five_highest_state_mmr": highest.to_dict(orient="records"),
            "five_lowest_state_mmr": lowest.to_dict(orient="records")
        }

class ReportExporter:
    """Exports analysis results to JSON and a human-readable text report."""
    def export(self, results: dict):
        json_path = OUTPUT_DIR / "application_analysis_output.json"
        text_path = OUTPUT_DIR / "application_analysis_output.txt"
        try:
            json_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
            lines = [
                "HEALTHCARE PATIENT & HOSPITAL ANALYTICS – INDIA",
                "=" * 52,
                f"India MMR (SRS 2021-23): {results['india_mmr_srs_2021_23']} per 100,000 live births",
                f"Institutional deliveries FY 2022-23: {results['deliveries_fy_2022_23']:,}",
                f"Institutional deliveries FY 2024-25: {results['deliveries_fy_2024_25']:,}",
                f"Change: {results['delivery_change']:,} ({results['delivery_change_percent']}%)",
                "",
                "Five highest listed state MMR values (SRS 2021-23):"
            ]
            lines.extend(f"- {r['State_UT']}: {r['SRS_2021_23']}" for r in results["five_highest_state_mmr"])
            lines.append("")
            lines.append("Five lowest listed state MMR values (SRS 2021-23):")
            lines.extend(f"- {r['State_UT']}: {r['SRS_2021_23']}" for r in results["five_lowest_state_mmr"])
            text_path.write_text("\\n".join(lines), encoding="utf-8")
            return json_path, text_path
        except OSError as exc:
            raise RuntimeError(f"Unable to write analysis output: {exc}") from exc

def main():
    try:
        source = CSVDataSource()
        mmr = source.load("india_state_maternal_mortality_srs.csv")
        deliveries = source.load("india_hmis_institutional_deliveries.csv")
        dataset = HealthcareDataset(mmr, deliveries)
        engine = MaternalHealthAnalytics()
        results = engine.analyse(dataset)
        json_file, text_file = ReportExporter().export(results)
        print("SUCCESS: Healthcare analytics completed.")
        print(f"JSON output: {json_file}")
        print(f"Text output: {text_file}")
        print(f"Delivery count change: {results['delivery_change']:,} ({results['delivery_change_percent']}%)")
    except (ValueError, RuntimeError, KeyError, IndexError) as exc:
        print(f"ERROR: {exc}")
        raise SystemExit(1)

if __name__ == "__main__":
    main()
