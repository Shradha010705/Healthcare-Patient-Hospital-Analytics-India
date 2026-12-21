# Data sources, methodology and limitations

## Source A – HMIS institutional deliveries
Government of India, Ministry of Health and Family Welfare, Press Information Bureau release:
“Steps taken for Reducing Maternal Mortality”, 13 March 2026, Release ID 285898.
Annexure II reports India totals for FY 2022-23, FY 2023-24 and FY 2024-25, explicitly citing HMIS.

Values:
- FY 2022-23: 20,165,533
- FY 2023-24: 19,799,153
- FY 2024-25: 19,355,420

## Source B – State/UT MMR
Same PIB release, Annexure I, sourced to the Sample Registration System (SRS), Registrar General of India. It provides state/UT values for SRS periods 2019-21, 2020-22 and 2021-23. Units are maternal deaths per 100,000 live births.

## HMIS metadata context
MoSPI, Compendium of Datasets and Registries in India, 2024, HMIS entry: HMIS is administrative data collected monthly; service-delivery modules include maternal health, child health and immunisation, family planning, vector-borne disease, TB, morbidity/mortality, OPD/IPD and surgeries. Disaggregation includes All India, state, district, sub-district and health-facility levels. The compendium identifies the HMIS portal publications/reports as the dissemination route.

## Processing
- Transcribed published tables into tidy CSV files.
- Preserved the source's reporting periods and units.
- Calculated absolute and percentage change for the institutional-delivery series.
- Calculated absolute and percentage change in state MMR from SRS 2019-21 to SRS 2021-23.
- Generated charts and a workbook from the same tables.
- No imputation or synthetic data generation was used.

## Limitations
- This is a summary-indicator project, not a full HMIS facility-level extract.
- State MMR is SRS data, not HMIS.
- The three-year HMIS institutional-delivery series is national-level only; it does not support state ranking or district comparisons.
- Reported totals can be influenced by coverage, reporting completeness and population/service-use changes.
- No patient-level records, diagnoses, bed occupancy, hospital staffing or individual outcomes are included.
