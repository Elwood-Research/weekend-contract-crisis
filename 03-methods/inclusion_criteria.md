# Inclusion and Exclusion Criteria

## Facility Inclusion
- Must be a Medicare-certified nursing home reporting to the PBJ system.
- Must have reported staffing data for at least 50% of the days in each quarter of the study period (2022Q1-2024Q2) to ensure longitudinal stability.
- Must have a non-zero daily resident census (MDScensus > 0).

## Daily Record Exclusion
- **Aberrant Staffing**: Days with total nurse staffing > 12 hours per resident per day (HPRD).
- **Zero Staffing**: Days with zero total nursing hours (RN + LPN + CNA).
- **Holidays**: Federal holidays will be excluded to avoid staffing anomalies related to holiday pay and scheduling.
  - New Year's Day, MLK Jr. Day, Memorial Day, Juneteenth, Independence Day, Labor Day, Veterans Day, Thanksgiving, Christmas.

## Outlier Handling
- Apply $|z| > 4$ rule for:
  - Total Nursing HPRD
  - Contract Dependency Ratios (Total, RN, LPN, CNA)
- Document all exclusions in the STROBE flow diagram.
