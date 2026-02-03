# Research Plan: Weekend Contract Crisis

## Study Design
- **Type**: Cross-sectional analysis of daily staffing patterns with temporal trends.
- **Time Period**: January 2022 - June 2024 (CY2022Q1 - CY2024Q2).
- **Unit of Analysis**: Daily facility-level records, aggregated to weekday/weekend patterns.

## Inclusion & Exclusion Criteria
### Facility Inclusion:
- Medicare-certified nursing homes reporting to PBJ system.
- Complete daily staffing data for RN, LPN, and CNA categories.
- Non-zero daily census (MDScensus > 0).
- Consistent reporting across study period (report on >50% of days in each quarter).

### Daily Record Exclusion:
- Days with aberrant staffing (>12 hours per resident per day for total nurse staffing).
- Days with zero total nursing hours.
- Federal holidays.

### Outlier Handling:
- Remove observations with |z-score| > 4 for continuous variables.

## Analytical Plan
1. **Data Prep**: Load 10 quarters, extract day-of-week, calculate ratios, filter by criteria, aggregate.
2. **Descriptive**: 7-day patterns, heatmaps, state/region summaries, YoY trends.
3. **Primary Analysis**: Paired t-tests, mixed-effects models (facility clustering), geographic ANOVA, temporal trend regression.
4. **Sensitivity**: Stratify by size, staff category, and exclude surge periods.
