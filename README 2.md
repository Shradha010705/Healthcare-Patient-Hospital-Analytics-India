# Healthcare Patient & Hospital Analytics – India

## Project status and scope
This submission is a reproducible, India-focused maternal-health analytics project using two verified public-data extracts:
1. HMIS-reported national institutional-delivery counts for FY 2022-23, FY 2023-24 and FY 2024-25.
2. State/UT-wise Maternal Mortality Ratio (MMR) for SRS periods 2019-21, 2020-22 and 2021-23.

**Important source distinction:** institutional-delivery counts are sourced to HMIS. State-wise MMR is sourced to the Sample Registration System (SRS), not HMIS. The project does not claim that the SRS table is HMIS data.

The complete national HMIS monthly/facility-level extract could not be accessed through the blocked third-party Dataful host. Therefore this deliverable uses accessible official government-published summary tables and transparently limits its conclusions to those indicators. It is not a patient-level dataset and contains no personal health information.

## Folder guide
- `01_Data/`: source datasets in CSV format.
- `02_Source_Code/`: reproducible Python analysis.
- `03_Results/`: Excel workbook and calculated results.
- `04_Charts/`: generated charts.
- `05_Report/`: final project report PDF.
- `06_Documentation/`: sources, methodology, limitations and submission checklist.

## Run locally on macOS (Apple Silicon)
1. Install Python 3 if it is not already installed.
2. Open Terminal and move into the extracted project folder.
3. Create an environment: `python3 -m venv .venv`
4. Activate it: `source .venv/bin/activate`
5. Install dependencies: `python -m pip install pandas matplotlib openpyxl`
6. Run: `python 02_Source_Code/india_healthcare_analysis.py`

The script reads the included CSV files and writes reproducible CSV results and charts. No API key, paid service, Power BI or login is required.

## Main findings
- India MMR (SRS 2021-23): 88 deaths per 100,000 live births.
- HMIS institutional deliveries: 20,165,533 in FY 2022-23 and 19,355,420 in FY 2024-25.
- Change over the two-year interval: -810,113 deliveries (-4.02%).

## Interpretation caution
A change in reported institutional-delivery counts is not, by itself, proof of improved or worsened quality or access. Population size, reporting completeness, service use and other factors may affect totals. MMR is a ratio and is not directly comparable to raw delivery counts.

## OOP application
`02_Source_Code/healthcare_analytics_app.py` is the main object-oriented application. It demonstrates:
- Abstraction using `DataSource` and `AnalyticsEngine` abstract base classes.
- Inheritance through `CSVDataSource` and `MaternalHealthAnalytics`.
- Encapsulation through private dataset attributes and validated properties.
- File handling for CSV input and JSON/TXT output.
- Exception handling for missing files, invalid schemas, parsing errors and output failures.
- Multiple classes with clear responsibilities.
