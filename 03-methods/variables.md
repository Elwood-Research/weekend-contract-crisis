# Variable Definitions

## Facility Identifiers
| PBJ Variable | Human-Readable Label | Type | Description |
|--------------|---------------------|------|-------------|
| PROVNUM | Facility Provider Number | String | Medicare provider number (6 chars) |
| STATE | State | String | Postal abbreviation |
| COUNTY_FIPS | County FIPS Code | String | FIPS code for county |
| MDScensus | Daily Resident Census | Integer | MDS-based resident count |

## Nursing Staff Hours
| PBJ Variable | Human-Readable Label | Type | Description |
|--------------|---------------------|------|-------------|
| Hrs_RN_emp | Registered Nurse Employee Hours | Numeric | Paid hours for RN employees |
| Hrs_RN_ctr | Registered Nurse Contract Hours | Numeric | Paid hours for RN contract staff |
| Hrs_RN | Registered Nurse Total Hours | Numeric | Total paid RN hours |
| Hrs_LPN_emp | LPN Employee Hours | Numeric | Paid hours for LPN employees |
| Hrs_LPN_ctr | LPN Contract Hours | Numeric | Paid hours for LPN contract staff |
| Hrs_LPN | LPN Total Hours | Numeric | Total paid LPN hours |
| Hrs_CNA_emp | CNA Employee Hours | Numeric | Paid hours for CNA employees |
| Hrs_CNA_ctr | CNA Contract Hours | Numeric | Paid hours for CNA contract staff |
| Hrs_CNA | CNA Total Hours | Numeric | Total paid CNA hours |

## Derived Variables
- **Contract Dependency Ratio**: Contract Hours / Total Hours (by category and overall)
- **Weekend Contract Premium**: Weekend Contract Ratio - Weekday Contract Ratio
- **Direct Care Hours Per Resident Day**: Total Direct Care Hours / MDScensus
- **WorkDate Day of Week**: 0=Monday, ..., 6=Sunday
- **Is Weekend**: Boolean (Saturday/Sunday)
