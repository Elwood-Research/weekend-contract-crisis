# Methodology: Weekend Contract Crisis

## Data Sources
- **CMS Payroll-Based Journal (PBJ)**: Daily facility-level staffing records for RN, LPN, and CNA categories.
- **MDS Census**: Daily resident counts used to calculate staffing hours per resident day.
- **Provider Information**: Facility characteristics including state and county FIPS.

## Study Period
- January 1, 2022, to June 30, 2024 (CY2022Q1 through CY2024Q2).

## Variable Definitions
- **Contract Dependency Ratio**: $\frac{\text{Contract Hours}}{\text{Total Hours}}$ for each staff category.
- **Weekend Contract Premium**: $\text{Weekend Ratio} - \text{Weekday Ratio}$.
- **Direct Care Hours Per Resident Day (HPRD)**: $\frac{\text{Total RN + LPN + CNA Hours}}{\text{MDScensus}}$.

## Analytical Approach
### 1. Data Processing
- Daily records will be processed to extract day-of-week and classify days as Weekday (Mon-Fri) or Weekend (Sat-Sun).
- Ratios and HPRD will be calculated at the facility-day level.

### 2. Statistical Analysis
- **Descriptive**: Mean and standard deviation of contract ratios by day-of-week, state, and region.
- **Mixed-Effects Models**: Used to estimate the "weekend effect" while accounting for facility-level clustering.
  - Model: $Ratio_{ij} = \beta_0 + \beta_1 Weekend_{ij} + \gamma X_{i} + \epsilon_{ij}$
  - Where $i$ is facility, $j$ is day, $X_i$ are facility characteristics (size, region).
- **ANOVA**: Compare weekend premiums across states and census regions to identify geographic hotspots.
- **Trend Analysis**: Linear regression of the weekend premium over calendar quarters to assess temporal changes.

### 3. Outlier Handling
- Observations with $|z| > 4$ for continuous variables (contract ratios, HPRD) will be excluded.
- Categorical levels with $<5\%$ membership will be excluded or grouped.

### 4. Software
- Analysis will be performed using Python in a secure Docker vault environment.
